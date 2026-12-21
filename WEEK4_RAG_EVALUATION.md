# SmartFactory 360 - RAG Evaluation Results

**Evaluation type:** Actual local RAG execution
**CSV rows:** 200000
**Low-stock records:** 10094
**Normal-stock records:** 189906
**Role-based documents:** 66564
**Documents by role:** `{'admin': 11094, 'management': 11094, 'supply_chain_manager': 11094, 'inventory_manager': 11094, 'procurement_manager': 11094, 'supplier_manager': 11094}`
**Role vector index size:** 148.53 MB
**Tests executed:** 10
**PASS:** 8
**FAIL:** 2
**ERROR:** 0

## Test results

### Test 1
- **Test type:** record
- **Question:** For product Brandd / Fashion / PRD0000001 (product ID: PRD0000001), what is its current stock?
- **Role:** Inventory Manager
- **Expected CSV value:** 660
- **Rewritten query:** Current stock level for product PRD0000001 (Brandd Fashion)
- **Actual answer:** The current stock for product **PRD0000001** (Brandd, Fashion) is **660 units**.
- **Verdict:** PASS
- **Failure analysis:** Target product was retrieved and answer matches CSV.
- **MMR results:** 3
- **BM25 results:** 5
- **Hybrid results:** 5
- **Retrieved sources:**
  - product_id: PRD0107344 product_category: Fashion brand: Brandd current_stock: 227 reorder_level: 295 safety_stock: 325 inventory_turnover: 15.51 inventory_status: LOW STOCK warehouse_id: WH496 warehouse_location: East
  - product_id: PRD0000594 product_category: Fashion brand: Brandc current_stock: 9782 reorder_level: 216 safety_stock: 338 inventory_turnover: 11.09 inventory_status: NORMAL STOCK warehouse_id: WH180 warehouse_location: East
  - product_id: PRD0005532 product_category: Fashion brand: Branda current_stock: 319 reorder_level: 546 safety_stock: 271 inventory_turnover: 14.37 inventory_status: LOW STOCK warehouse_id: WH089 warehouse_location: North
  - product_id: PRD0000001 product_category: Fashion brand: Brandd current_stock: 660 reorder_level: 146 safety_stock: 317 inventory_turnover: 16.13 inventory_status: NORMAL STOCK warehouse_id: WH052 warehouse_location: North
  - product_id: PRD0001044 product_category: Health brand: Branda current_stock: 4500 reorder_level: 298 safety_stock: 459 inventory_turnover: 13.78 inventory_status: NORMAL STOCK warehouse_id: WH049 warehouse_location: East

### Test 2
- **Test type:** record
- **Question:** For product Brandb / Home / PRD0000002 (product ID: PRD0000002), what is its reorder level?
- **Role:** Inventory Manager
- **Expected CSV value:** 176
- **Rewritten query:** Reorder level for product PRD0000002 (Brandb Home)
- **Actual answer:** The reorder level for product **PRD0000002** (Brandb, Home) is **176**.
- **Verdict:** PASS
- **Failure analysis:** Target product was retrieved and answer matches CSV.
- **MMR results:** 3
- **BM25 results:** 5
- **Hybrid results:** 5
- **Retrieved sources:**
  - product_id: PRD0185572 product_category: Health brand: Brandb current_stock: 327 reorder_level: 860 safety_stock: 183 inventory_turnover: 15.65 inventory_status: LOW STOCK warehouse_id: WH065 warehouse_location: East
  - product_id: PRD0110587 product_category: Home brand: Brandc current_stock: 327 reorder_level: 698 safety_stock: 163 inventory_turnover: 7.75 inventory_status: LOW STOCK warehouse_id: WH272 warehouse_location: West
  - product_id: PRD0063818 product_category: Fashion brand: Brandb current_stock: 219 reorder_level: 798 safety_stock: 436 inventory_turnover: 5.87 inventory_status: LOW STOCK warehouse_id: WH236 warehouse_location: West
  - product_id: PRD0000002 product_category: Home brand: Brandb current_stock: 1681 reorder_level: 176 safety_stock: 219 inventory_turnover: 1.11 inventory_status: NORMAL STOCK warehouse_id: WH054 warehouse_location: West
  - product_id: PRD0001044 product_category: Health brand: Branda current_stock: 4500 reorder_level: 298 safety_stock: 459 inventory_turnover: 13.78 inventory_status: NORMAL STOCK warehouse_id: WH049 warehouse_location: East

### Test 3
- **Test type:** record
- **Question:** For product Brandc / Electronics / PRD0000003 (product ID: PRD0000003), what is its safety stock?
- **Role:** Inventory Manager
- **Expected CSV value:** 109
- **Rewritten query:** Safety stock for product PRD0000003 (Brandc Electronics)
- **Actual answer:** The safety stock for product PRD0000003 (Brandc, Electronics) is **109**.
- **Verdict:** PASS
- **Failure analysis:** Target product was retrieved and answer matches CSV.
- **MMR results:** 3
- **BM25 results:** 5
- **Hybrid results:** 5
- **Retrieved sources:**
  - product_id: PRD0010893 product_category: Electronics brand: Brandc current_stock: 207 reorder_level: 888 safety_stock: 268 inventory_turnover: 3.82 inventory_status: LOW STOCK warehouse_id: WH084 warehouse_location: South
  - product_id: PRD0000513 product_category: Electronics brand: Brandb current_stock: 441 reorder_level: 266 safety_stock: 96 inventory_turnover: 15.87 inventory_status: NORMAL STOCK warehouse_id: WH009 warehouse_location: East
  - product_id: PRD0000779 product_category: Electronics brand: Branda current_stock: 8722 reorder_level: 800 safety_stock: 442 inventory_turnover: 3.59 inventory_status: NORMAL STOCK warehouse_id: WH006 warehouse_location: East
  - product_id: PRD0000003 product_category: Electronics brand: Brandc current_stock: 8195 reorder_level: 714 safety_stock: 109 inventory_turnover: 8.38 inventory_status: NORMAL STOCK warehouse_id: WH286 warehouse_location: West
  - product_id: PRD0001044 product_category: Health brand: Branda current_stock: 4500 reorder_level: 298 safety_stock: 459 inventory_turnover: 13.78 inventory_status: NORMAL STOCK warehouse_id: WH049 warehouse_location: East

### Test 4
- **Test type:** record
- **Question:** For product Brandc / Food / PRD0000004 (product ID: PRD0000004), what is its supplier ID?
- **Role:** Procurement Manager
- **Expected CSV value:** SUP0201
- **Rewritten query:** Supplier ID for product PRD0000004 (Brandc Food)
- **Actual answer:** The supplier ID for product PRD0000004 is **SUP0201**.
- **Verdict:** PASS
- **Failure analysis:** Target product was retrieved and answer matches CSV.
- **MMR results:** 3
- **BM25 results:** 5
- **Hybrid results:** 5
- **Retrieved sources:**
  - product_id: PRD0161451 product_category: Food supplier_id: SUP1803 supplier_rating: 1.19 lead_time_days: 31
  - product_id: PRD0000589 product_category: Food supplier_id: SUP0510 supplier_rating: 1.16 lead_time_days: 42
  - product_id: PRD0113590 product_category: Food supplier_id: SUP1169 supplier_rating: 1.83 lead_time_days: 59
  - product_id: PRD0000004 product_category: Food supplier_id: SUP0201 supplier_rating: 1.57 lead_time_days: 40
  - product_id: PRD0001044 product_category: Health supplier_id: SUP2190 supplier_rating: 4.49 lead_time_days: 2

### Test 5
- **Test type:** record
- **Question:** For product Branda / Fashion / PRD0000005 (product ID: PRD0000005), what is its supplier rating?
- **Role:** Procurement Manager
- **Expected CSV value:** 1.53
- **Rewritten query:** Supplier rating for product PRD0000005 (Branda / Fashion)
- **Actual answer:** The supplier rating for product **PRD0000005** (Branda / Fashion) is **1.53**.
- **Verdict:** PASS
- **Failure analysis:** Target product was retrieved and answer matches CSV.
- **MMR results:** 3
- **BM25 results:** 5
- **Hybrid results:** 5
- **Retrieved sources:**
  - product_id: PRD0000280 product_category: Fashion supplier_id: SUP0098 supplier_rating: 1.32 lead_time_days: 61
  - product_id: PRD0069749 product_category: Fashion supplier_id: SUP3713 supplier_rating: 1.29 lead_time_days: 87
  - product_id: PRD0000568 product_category: Fashion supplier_id: SUP0796 supplier_rating: 3.86 lead_time_days: 87
  - product_id: PRD0000005 product_category: Fashion supplier_id: SUP3354 supplier_rating: 1.53 lead_time_days: 63
  - product_id: PRD0001044 product_category: Health supplier_id: SUP2190 supplier_rating: 4.49 lead_time_days: 2

### Test 6
- **Test type:** record
- **Question:** For product Brandb / Food / PRD0000006 (product ID: PRD0000006), what is its lead time in days?
- **Role:** Procurement Manager
- **Expected CSV value:** 64
- **Rewritten query:** Lead time in days for Brandb Food product PRD0000006
- **Actual answer:** The lead time for product PRD0000006 is **64 days**.
- **Verdict:** PASS
- **Failure analysis:** Target product was retrieved and answer matches CSV.
- **MMR results:** 3
- **BM25 results:** 5
- **Hybrid results:** 5
- **Retrieved sources:**
  - product_id: PRD0006510 product_category: Food supplier_id: SUP0740 supplier_rating: 2.38 lead_time_days: 77
  - product_id: PRD0047060 product_category: Food supplier_id: SUP2956 supplier_rating: 3.18 lead_time_days: 32
  - product_id: PRD0049550 product_category: Food supplier_id: SUP0731 supplier_rating: 3.48 lead_time_days: 26
  - product_id: PRD0000006 product_category: Food supplier_id: SUP0378 supplier_rating: 3.59 lead_time_days: 64
  - product_id: PRD0198435 product_category: Food supplier_id: SUP3478 supplier_rating: 2.54 lead_time_days: 58

### Test 7
- **Test type:** record
- **Question:** For product Brandb / Health / PRD0000007 (product ID: PRD0000007), what is its product category?
- **Role:** Supply Chain Manager
- **Expected CSV value:** Health
- **Rewritten query:** Product category for product ID PRD0000007 (Brandb Health)
- **Actual answer:** Health
- **Verdict:** PASS
- **Failure analysis:** Target product was retrieved and answer matches CSV.
- **MMR results:** 0
- **BM25 results:** 5
- **Hybrid results:** 5
- **Retrieved sources:**
  - product_id: PRD0000007 product_category: Health brand: Brandb sku: SKU963399 current_stock: 749 reorder_level: 378 safety_stock: 410 inventory_turnover: 18.83 supplier_id: SUP1203 supplier_rating: 1.34 lead_time_days: 63 warehouse_id: WH110 warehouse_location: South storage_capacity: 93013 utilizati
  - product_id: PRD0001044 product_category: Health brand: Branda sku: SKU793036 current_stock: 4500 reorder_level: 298 safety_stock: 459 inventory_turnover: 13.78 supplier_id: SUP2190 supplier_rating: 4.49 lead_time_days: 2 warehouse_id: WH049 warehouse_location: East storage_capacity: 23201 utilizatio
  - product_id: PRD0000028 product_category: Home brand: Brandd sku: SKU498299 current_stock: 125 reorder_level: 742 safety_stock: 388 inventory_turnover: 7.55 supplier_id: SUP0003 supplier_rating: 1.52 lead_time_days: 37 warehouse_id: WH110 warehouse_location: West storage_capacity: 46732 utilization_r
  - product_id: PRD0001052 product_category: Fashion brand: Brandc sku: SKU619794 current_stock: 2090 reorder_level: 703 safety_stock: 144 inventory_turnover: 6.06 supplier_id: SUP4853 supplier_rating: 4.62 lead_time_days: 42 warehouse_id: WH124 warehouse_location: North storage_capacity: 94982 utilizat
  - product_id: PRD0001050 product_category: Food brand: Brandc sku: SKU648544 current_stock: 3655 reorder_level: 955 safety_stock: 21 inventory_turnover: 19.88 supplier_id: SUP0319 supplier_rating: 3.65 lead_time_days: 64 warehouse_id: WH024 warehouse_location: North storage_capacity: 50791 utilization

### Test 8
- **Test type:** missing
- **Question:** For product ID NONEXISTENT_PRODUCT_987654321, what is its current stock?
- **Role:** Inventory Manager
- **Expected CSV value:** No matching product record
- **Rewritten query:** Current stock for product ID NONEXISTENT_PRODUCT_987654321
- **Actual answer:** I could not find this information in the available records.
- **Verdict:** PASS
- **Failure analysis:** System refused the nonexistent product request.
- **MMR results:** 3
- **BM25 results:** 5
- **Hybrid results:** 5
- **Retrieved sources:**
  - product_id: PRD0147142 product_category: Electronics brand: Brandd current_stock: 390 reorder_level: 700 safety_stock: 404 inventory_turnover: 19.75 inventory_status: LOW STOCK warehouse_id: WH185 warehouse_location: South
  - product_id: PRD0016521 product_category: Health brand: Brandd current_stock: 404 reorder_level: 430 safety_stock: 219 inventory_turnover: 17.52 inventory_status: LOW STOCK warehouse_id: WH347 warehouse_location: North
  - product_id: PRD0001012 product_category: Home brand: Brandd current_stock: 6929 reorder_level: 609 safety_stock: 313 inventory_turnover: 19.7 inventory_status: NORMAL STOCK warehouse_id: WH357 warehouse_location: North
  - product_id: PRD0001052 product_category: Fashion brand: Brandc current_stock: 2090 reorder_level: 703 safety_stock: 144 inventory_turnover: 6.06 inventory_status: NORMAL STOCK warehouse_id: WH124 warehouse_location: North
  - product_id: PRD0001050 product_category: Food brand: Brandc current_stock: 3655 reorder_level: 955 safety_stock: 21 inventory_turnover: 19.88 inventory_status: NORMAL STOCK warehouse_id: WH024 warehouse_location: North

### Test 9
- **Test type:** aggregate
- **Question:** What is the total current stock across all products?
- **Role:** Admin
- **Expected CSV value:** 1000224180
- **Rewritten query:** Total current stock for all products
- **Actual answer:** The total current stock across all listed products is **6,016 units**.
- **Verdict:** FAIL
- **Failure analysis:** Aggregate answer differs from CSV calculation. Top-k retrieval may not contain enough records to calculate a dataset-wide result.
- **MMR results:** 3
- **BM25 results:** 5
- **Hybrid results:** 5
- **Retrieved sources:**
  - product_id: PRD0162025 product_category: Home brand: Brandb sku: SKU330944 current_stock: 144 reorder_level: 325 safety_stock: 318 inventory_turnover: 0.93 supplier_id: SUP4594 supplier_rating: 4.41 lead_time_days: 65 warehouse_id: WH269 warehouse_location: North storage_capacity: 4593 utilization_r
  - product_id: PRD0004758 product_category: Fashion brand: Brandb sku: SKU918022 current_stock: 39 reorder_level: 491 safety_stock: 357 inventory_turnover: 16.92 supplier_id: SUP0436 supplier_rating: 4.45 lead_time_days: 70 warehouse_id: WH406 warehouse_location: North storage_capacity: 26279 utilizati
  - product_id: PRD0131252 product_category: Electronics brand: Brandb sku: SKU382402 current_stock: 88 reorder_level: 485 safety_stock: 70 inventory_turnover: 8.13 supplier_id: SUP3286 supplier_rating: 2.57 lead_time_days: 7 warehouse_id: WH344 warehouse_location: North storage_capacity: 27836 utilizat
  - product_id: PRD0001052 product_category: Fashion brand: Brandc sku: SKU619794 current_stock: 2090 reorder_level: 703 safety_stock: 144 inventory_turnover: 6.06 supplier_id: SUP4853 supplier_rating: 4.62 lead_time_days: 42 warehouse_id: WH124 warehouse_location: North storage_capacity: 94982 utilizat
  - product_id: PRD0001050 product_category: Food brand: Brandc sku: SKU648544 current_stock: 3655 reorder_level: 955 safety_stock: 21 inventory_turnover: 19.88 supplier_id: SUP0319 supplier_rating: 3.65 lead_time_days: 64 warehouse_id: WH024 warehouse_location: North storage_capacity: 50791 utilization

### Test 10
- **Test type:** aggregate
- **Question:** How many products are currently classified as low stock?
- **Role:** Admin
- **Expected CSV value:** 10094
- **Rewritten query:** Number of products with low stock.
- **Actual answer:** 0
- **Verdict:** FAIL
- **Failure analysis:** Aggregate answer differs from CSV calculation. Top-k retrieval may not contain enough records to calculate a dataset-wide result.
- **MMR results:** 0
- **BM25 results:** 5
- **Hybrid results:** 5
- **Retrieved sources:**
  - product_id: PRD0001052 product_category: Fashion brand: Brandc sku: SKU619794 current_stock: 2090 reorder_level: 703 safety_stock: 144 inventory_turnover: 6.06 supplier_id: SUP4853 supplier_rating: 4.62 lead_time_days: 42 warehouse_id: WH124 warehouse_location: North storage_capacity: 94982 utilizat
  - product_id: PRD0001050 product_category: Food brand: Brandc sku: SKU648544 current_stock: 3655 reorder_level: 955 safety_stock: 21 inventory_turnover: 19.88 supplier_id: SUP0319 supplier_rating: 3.65 lead_time_days: 64 warehouse_id: WH024 warehouse_location: North storage_capacity: 50791 utilization
  - product_id: PRD0001049 product_category: Fashion brand: Brandb sku: SKU447891 current_stock: 2206 reorder_level: 323 safety_stock: 211 inventory_turnover: 17.37 supplier_id: SUP0984 supplier_rating: 2.89 lead_time_days: 17 warehouse_id: WH430 warehouse_location: East storage_capacity: 88786 utilizat
  - product_id: PRD0001048 product_category: Health brand: Brandc sku: SKU679503 current_stock: 8969 reorder_level: 75 safety_stock: 213 inventory_turnover: 15.68 supplier_id: SUP1215 supplier_rating: 2.77 lead_time_days: 8 warehouse_id: WH404 warehouse_location: South storage_capacity: 20800 utilizatio
  - product_id: PRD0001047 product_category: Home brand: Branda sku: SKU470226 current_stock: 7110 reorder_level: 626 safety_stock: 414 inventory_turnover: 11.63 supplier_id: SUP3547 supplier_rating: 2.94 lead_time_days: 35 warehouse_id: WH098 warehouse_location: West storage_capacity: 49111 utilization

## Index files

- `data\role_vectorstore\index.faiss`
- `data\role_vectorstore\index.pkl`

## Chunking explanation

The role-based preparation pipeline creates role-specific documents from product records. It does not configure a fixed token-based chunk size or overlap. Therefore, fixed chunk size and overlap are reported as not configured.

## Evaluation limitations

Record-level PASS requires the target product ID to appear in retrieved source text and the expected CSV value to appear in the generated answer.

The missing-product test checks whether the system refuses an unavailable product request.

Aggregate questions compare the generated answer with calculations over the complete CSV dataset. The current top-k retrieval pipeline may not provide enough records for exact aggregate calculations.

A PASS for an aggregate question means the expected number appeared in the answer; it does not independently prove that the LLM calculated it from all records.
