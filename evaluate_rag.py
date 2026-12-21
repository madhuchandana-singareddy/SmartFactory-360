
import json
import re
import math
from pathlib import Path
from collections import Counter

import pandas as pd

from src.rag_engine import answer_question


BASE_DIR = Path(__file__).resolve().parent

CSV_PATH = BASE_DIR / "data" / "manufacture cleaned set.csv"
DOCS_PATH = BASE_DIR / "data" / "processed" / "role_documents.jsonl"
INDEX_PATH = BASE_DIR / "data" / "role_vectorstore"
REPORT_PATH = BASE_DIR / "WEEK4_RAG_EVALUATION.md"


def clean_value(value):
    if pd.isna(value):
        return ""

    if isinstance(value, float) and value.is_integer():
        return str(int(value))

    return str(value).strip()


def find_column(df, requested):
    normalized = {
        re.sub(r"[^a-z0-9]", "", str(col).lower()): col
        for col in df.columns
    }

    key = re.sub(r"[^a-z0-9]", "", requested.lower())

    return normalized.get(key)


def number_matches(expected, answer):
    try:
        expected_number = float(expected.replace(",", ""))
    except (ValueError, AttributeError):
        return False

    numbers = re.findall(
        r"-?\d+(?:,\d{3})*(?:\.\d+)?",
        answer
    )

    for number in numbers:
        try:
            actual_number = float(number.replace(",", ""))

            if math.isclose(
                actual_number,
                expected_number,
                rel_tol=0,
                abs_tol=0.0001
            ):
                return True

        except ValueError:
            continue

    return False


def answer_contains_expected(expected, answer):
    if not expected or not answer:
        return False

    try:
        float(expected.replace(",", ""))
        return number_matches(expected, answer)

    except (ValueError, AttributeError):
        return expected.lower() in answer.lower()


def get_product_identity(row, df, product_id):
    parts = []

    for field in ["product_name", "brand", "product_category"]:
        column = find_column(df, field)

        if column:
            value = clean_value(row[column])

            if value and value not in parts:
                parts.append(value)

    if product_id and product_id not in parts:
        parts.append(product_id)

    return " / ".join(parts)


def get_source_text(sources):
    if not sources:
        return []

    if isinstance(sources, str):
        return [sources]

    result = []

    for source in sources:
        if isinstance(source, str):
            result.append(source)
        else:
            result.append(str(source))

    return result


def build_tests(df):
    """Create 10 tests: 7 record, 1 missing ID, 2 aggregate."""

    id_column = find_column(df, "product_id")

    if not id_column:
        raise ValueError("product_id column not found in CSV.")

    tests = []

    targets = [
        ("current_stock", "Inventory Manager", "current stock"),
        ("reorder_level", "Inventory Manager", "reorder level"),
        ("safety_stock", "Inventory Manager", "safety stock"),
        ("supplier_id", "Procurement Manager", "supplier ID"),
        ("supplier_rating", "Procurement Manager", "supplier rating"),
        ("lead_time_days", "Procurement Manager", "lead time in days"),
        ("product_category", "Supply Chain Manager", "product category"),
    ]

    selected_ids = set()

    for field, role, label in targets:

        column = find_column(df, field)

        if not column:
            continue

        selected = None

        for _, row in df.iterrows():

            pid = clean_value(row[id_column])
            value = clean_value(row[column])

            if pid and value and pid not in selected_ids:
                selected = row
                break

        if selected is None:
            continue

        pid = clean_value(selected[id_column])
        selected_ids.add(pid)

        identity = get_product_identity(selected, df, pid)

        tests.append({
            "kind": "record",
            "question": (
                f"For product {identity} "
                f"(product ID: {pid}), what is its {label}?"
            ),
            "role": role,
            "product_id": pid,
            "field": column,
            "expected": clean_value(selected[column]),
        })

    # Test 8: Nonexistent product ID

    missing_id = "NONEXISTENT_PRODUCT_987654321"

    tests.append({
        "kind": "missing",
        "question": (
            f"For product ID {missing_id}, "
            "what is its current stock?"
        ),
        "role": "Inventory Manager",
        "product_id": missing_id,
        "field": "current_stock",
        "expected": "No matching product record",
    })

    # Test 9: Total stock across the complete CSV

    stock_col = find_column(df, "current_stock")

    if stock_col:
        total_stock = clean_value(df[stock_col].sum())

        tests.append({
            "kind": "aggregate",
            "question": (
                "What is the total current stock "
                "across all products?"
            ),
            "role": "Admin",
            "product_id": "",
            "field": "current_stock total",
            "expected": total_stock,
        })

    # Test 10: Low-stock record count

    reorder_col = find_column(df, "reorder_level")

    if stock_col and reorder_col:

        low_count = int(
            (df[stock_col] <= df[reorder_col]).sum()
        )

        tests.append({
            "kind": "aggregate",
            "question": (
                "How many products are currently "
                "classified as low stock?"
            ),
            "role": "Admin",
            "product_id": "",
            "field": "low_stock_count",
            "expected": str(low_count),
        })

    if len(tests) != 10:
        raise ValueError(
            f"Expected 10 tests but generated {len(tests)}. "
            "Check CSV columns."
        )

    return tests


def collect_document_counts():

    if not DOCS_PATH.exists():
        return 0, {}

    counts = Counter()

    total = 0

    with DOCS_PATH.open("r", encoding="utf-8") as file:

        for line in file:

            if line.strip():

                doc = json.loads(line)

                counts[doc.get("role", "unknown")] += 1

                total += 1

    return total, dict(counts)


def get_index_size():

    if not INDEX_PATH.exists():
        return 0, []

    files = [
        p for p in INDEX_PATH.rglob("*")
        if p.is_file()
    ]

    total_bytes = sum(
        p.stat().st_size for p in files
    )

    names = [
        str(p.relative_to(BASE_DIR))
        for p in files
    ]

    return total_bytes / (1024 * 1024), names


def evaluate_verdict(test, answer, sources):

    kind = test.get("kind", "record")

    source_text = "\n".join(sources)

    product_id = test.get("product_id", "")

    source_has_product = (
        product_id in source_text if product_id else False
    )

    expected_found = answer_contains_expected(
        test["expected"],
        answer
    )

    refusal_phrases = [
        "could not find",
        "not found",
        "no matching",
        "no relevant",
        "unavailable",
        "cannot find",
    ]

    if kind == "record":

        if source_has_product and expected_found:
            return (
                "PASS",
                "Target product was retrieved and answer matches CSV.",
            )

        elif not source_has_product:
            return (
                "FAIL",
                "Target product missing from retrieved sources. "
                "Possible FAISS/BM25 retrieval or role-filter issue.",
            )

        else:
            return (
                "FAIL",
                "Target product was retrieved, but answer "
                "does not match the expected CSV value.",
            )

    elif kind == "missing":

        refused = any(
            phrase in answer.lower()
            for phrase in refusal_phrases
        )

        if refused and not source_has_product:
            return (
                "PASS",
                "System refused the nonexistent product request.",
            )

        return (
            "FAIL",
            "System did not clearly refuse the nonexistent product request.",
        )

    elif kind == "aggregate":

        if expected_found:
            return (
                "PASS",
                "Answer contains the expected full-dataset aggregate value.",
            )

        return (
            "FAIL",
            "Aggregate answer differs from CSV calculation. "
            "Top-k retrieval may not contain enough records "
            "to calculate a dataset-wide result.",
        )

    return "ERROR", "Unknown evaluation test type."


def run_evaluation():

    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"CSV not found: {CSV_PATH}"
        )

    df = pd.read_csv(CSV_PATH)

    print("\n========== DATASET SUMMARY ==========")

    print("CSV rows:", len(df))
    print("CSV columns:", list(df.columns))

    stock_col = find_column(df, "current_stock")
    reorder_col = find_column(df, "reorder_level")

    low_stock_count = None
    normal_stock_count = None

    if stock_col and reorder_col:

        low_stock_count = int(
            (df[stock_col] <= df[reorder_col]).sum()
        )

        normal_stock_count = int(
            (df[stock_col] > df[reorder_col]).sum()
        )

    document_count, role_counts = collect_document_counts()

    index_size, index_files = get_index_size()

    print("Low stock records:", low_stock_count)
    print("Normal stock records:", normal_stock_count)
    print("Role-based documents:", document_count)
    print("Documents by role:", role_counts)
    print(f"Role index size: {index_size:.2f} MB")

    tests = build_tests(df)

    print(
        f"\n========== RUNNING {len(tests)} RAG TESTS =========="
    )

    results = []

    for number, test in enumerate(tests, start=1):

        print(f"\nTEST {number}/10")
        print("Test type:", test["kind"])
        print("Question:", test["question"])
        print("Role:", test["role"])
        print("Expected CSV value:", test["expected"])

        try:

            result = answer_question(
                test["question"],
                test["role"]
            )

            if not isinstance(result, dict):
                raise TypeError(
                    "answer_question() did not return a dictionary."
                )

            answer = str(result.get("answer", ""))

            rewritten = str(
                result.get("rewritten_query", "")
            )

            sources = get_source_text(
                result.get("sources", [])
            )

            verdict, reason = evaluate_verdict(
                test,
                answer,
                sources
            )

            item = {
                **test,
                "answer": answer,
                "rewritten_query": rewritten,
                "sources": sources,
                "verdict": verdict,
                "reason": reason,
                "mmr_results": result.get("mmr_results", "N/A"),
                "bm25_results": result.get("bm25_results", "N/A"),
                "hybrid_results": result.get("hybrid_results", "N/A"),
            }

        except Exception as error:

            item = {
                **test,
                "answer": "ERROR: " + str(error),
                "rewritten_query": "",
                "sources": [],
                "verdict": "ERROR",
                "reason": (
                    "RAG execution failed. Check API key, "
                    "model connection, vector index and Python environment."
                ),
                "mmr_results": "N/A",
                "bm25_results": "N/A",
                "hybrid_results": "N/A",
            }

        results.append(item)

        print("Rewritten query:", item["rewritten_query"])
        print("Actual answer:", item["answer"])

        print("Retrieved sources:")

        for source in item["sources"]:
            print("-", source[:500])

        print("Verdict:", item["verdict"])
        print("Reason:", item["reason"])

    passed = sum(
        r["verdict"] == "PASS" for r in results
    )

    failed = sum(
        r["verdict"] == "FAIL" for r in results
    )

    errors = sum(
        r["verdict"] == "ERROR" for r in results
    )

    # Build actual evaluation report.

    lines = [
        "# SmartFactory 360 - RAG Evaluation Results",
        "",
        "**Evaluation type:** Actual local RAG execution",
        f"**CSV rows:** {len(df)}",
        f"**Low-stock records:** {low_stock_count}",
        f"**Normal-stock records:** {normal_stock_count}",
        f"**Role-based documents:** {document_count}",
        f"**Documents by role:** `{role_counts}`",
        f"**Role vector index size:** {index_size:.2f} MB",
        f"**Tests executed:** {len(results)}",
        f"**PASS:** {passed}",
        f"**FAIL:** {failed}",
        f"**ERROR:** {errors}",
        "",
        "## Test results",
        "",
    ]

    for i, item in enumerate(results, start=1):

        lines.extend([
            f"### Test {i}",
            f"- **Test type:** {item['kind']}",
            f"- **Question:** {item['question']}",
            f"- **Role:** {item['role']}",
            f"- **Expected CSV value:** {item['expected']}",
            f"- **Rewritten query:** {item['rewritten_query']}",
            f"- **Actual answer:** {item['answer']}",
            f"- **Verdict:** {item['verdict']}",
            f"- **Failure analysis:** {item['reason']}",
            f"- **MMR results:** {item['mmr_results']}",
            f"- **BM25 results:** {item['bm25_results']}",
            f"- **Hybrid results:** {item['hybrid_results']}",
            "- **Retrieved sources:**",
        ])

        if item["sources"]:

            for source in item["sources"]:

                safe_source = source.replace("\n", " ")

                lines.append(
                    f"  - {safe_source[:700]}"
                )

        else:

            lines.append("  - No sources returned.")

        lines.append("")

    lines.extend([
        "## Index files",
        "",
    ])

    if index_files:

        lines.extend(
            f"- `{name}`" for name in index_files
        )

    else:

        lines.append("No role vector index files found.")

    lines.extend([
        "",
        "## Chunking explanation",
        "",
        "The role-based preparation pipeline creates "
        "role-specific documents from product records. "
        "It does not configure a fixed token-based chunk size "
        "or overlap. Therefore, fixed chunk size and overlap "
        "are reported as not configured.",
        "",
        "## Evaluation limitations",
        "",
        "Record-level PASS requires the target product ID "
        "to appear in retrieved source text and the expected "
        "CSV value to appear in the generated answer.",
        "",
        "The missing-product test checks whether the system "
        "refuses an unavailable product request.",
        "",
        "Aggregate questions compare the generated answer "
        "with calculations over the complete CSV dataset. "
        "The current top-k retrieval pipeline may not provide "
        "enough records for exact aggregate calculations.",
        "",
        "A PASS for an aggregate question means the expected "
        "number appeared in the answer; it does not independently "
        "prove that the LLM calculated it from all records.",
        "",
    ])

    REPORT_PATH.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    # Save machine-readable results too.

    json_path = BASE_DIR / "evaluation_results.json"

    json_path.write_text(
        json.dumps(results, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\n========== FINAL SUMMARY ==========")

    print("Tests executed:", len(results))
    print("PASS:", passed)
    print("FAIL:", failed)
    print("ERROR:", errors)

    print("\nMarkdown report saved to:", REPORT_PATH)
    print("JSON report saved to:", json_path)


if __name__ == "__main__":
    run_evaluation()
