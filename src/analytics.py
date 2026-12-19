
import pandas as pd
from pathlib import Path


# ==========================================
# 1. LOAD DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "manufacture cleaned set.csv"

if not DATASET_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

df = pd.read_csv(DATASET_PATH)

print("Analytics dataset loaded:", len(df), "records")


# ==========================================
# 2. HELPER FUNCTIONS
# ==========================================

def numeric(column):
    if column not in df.columns:
        return pd.Series(float("nan"), index=df.index)

    return pd.to_numeric(df[column], errors="coerce")


def safe_round(value, digits=2):
    if pd.isna(value):
        return None
    return round(float(value), digits)


def safe_int(value):
    if pd.isna(value):
        return 0
    return int(value)


def top_records(data, columns, limit=10):
    available = [
        col for col in columns
        if col in data.columns
    ]

    if not available:
        return []

    return (
        data[available]
        .head(limit)
        .where(pd.notna(data[available]), None)
        .to_dict(orient="records")
    )


# ==========================================
# 3. TOTAL PRODUCTS
# ==========================================

def total_products():
    return {
        "analysis": "Total Products Analysis",
        "total_products": len(df)
    }


# ==========================================
# 4. LOW STOCK PRODUCTS
# ==========================================

def low_stock_analysis():
    stock = numeric("current_stock")
    reorder = numeric("reorder_level")

    count = int((stock <= reorder).sum())

    return {
        "analysis": "Low Stock Analysis",
        "total_low_stock_products": count,
        "definition": "Current stock is less than or equal to reorder level."
    }


# ==========================================
# 5. NORMAL STOCK PRODUCTS
# ==========================================

def normal_stock_analysis():
    stock = numeric("current_stock")
    reorder = numeric("reorder_level")

    count = int((stock > reorder).sum())

    return {
        "analysis": "Normal Stock Analysis",
        "total_normal_stock_products": count
    }


# ==========================================
# 6. AVERAGE SUPPLIER RATING
# ==========================================

def average_supplier_rating():
    ratings = numeric("supplier_rating")

    return {
        "analysis": "Average Supplier Rating",
        "average_supplier_rating": safe_round(ratings.mean())
    }


# ==========================================
# 7. HIGH-RISK SUPPLIERS
# ==========================================

def high_risk_suppliers():

    if "supplier_id" not in df.columns:
        return {
            "analysis": "High-Risk Supplier Analysis",
            "error": "supplier_id column unavailable"
        }

    risk_data = df.copy()

    risk_data["risk_score"] = numeric("supply_disruption_risk")
    risk_data["supplier_rating"] = numeric("supplier_rating")

    high_risk = risk_data[
        risk_data["risk_score"] >= 70
    ]

    summary = (
        high_risk.groupby("supplier_id")
        .agg(
            supplier_rating=("supplier_rating", "mean"),
            risk_score=("risk_score", "mean")
        )
        .reset_index()
        .sort_values("risk_score", ascending=False)
    )

    return {
        "analysis": "High-Risk Supplier Analysis",
        "high_risk_supplier_count": int(
            summary["supplier_id"].nunique()
        ),
        "top_10_high_risk_suppliers": top_records(
            summary,
            [
                "supplier_id",
                "supplier_rating",
                "risk_score"
            ]
        )
    }


# ==========================================
# 8. INVENTORY OPTIMIZATION
# ==========================================

def inventory_optimization():
    scores = numeric("inventory_optimization_score")

    return {
        "analysis": "Inventory Optimization Analysis",
        "description": (
            "Inventory optimization maintains suitable stock levels "
            "while reducing stockouts, excess inventory and storage costs."
        ),
        "average_optimization_score": safe_round(scores.mean()),
        "highest_optimization_score": safe_round(scores.max()),
        "lowest_optimization_score": safe_round(scores.min())
    }


# ==========================================
# 9. STOCKOUT RISK
# ==========================================

def stockout_risk_analysis():

    data = df.copy()
    data["stockout_risk"] = numeric("stockout_risk")

    data = data.dropna(subset=["stockout_risk"])

    high = data[data["stockout_risk"] >= 70]

    medium = data[
        (data["stockout_risk"] >= 40) &
        (data["stockout_risk"] < 70)
    ]

    low = data[data["stockout_risk"] < 40]

    top = data.nlargest(10, "stockout_risk")

    return {
        "analysis": "Stockout Risk Analysis",
        "total_products_with_risk_data": len(data),
        "high_stockout_risk": len(high),
        "medium_stockout_risk": len(medium),
        "low_stockout_risk": len(low),
        "top_10_products": top_records(
            top,
            [
                "product_id",
                "product_category",
                "current_stock",
                "reorder_level",
                "stockout_risk"
            ]
        )
    }


# ==========================================
# 10. OVERSTOCK RISK
# ==========================================

def overstock_risk_analysis():

    data = df.copy()
    data["overstock_risk"] = numeric("overstock_risk")

    data = data.dropna(subset=["overstock_risk"])

    high = data[data["overstock_risk"] >= 70]

    medium = data[
        (data["overstock_risk"] >= 40) &
        (data["overstock_risk"] < 70)
    ]

    low = data[data["overstock_risk"] < 40]

    top = data.nlargest(10, "overstock_risk")

    return {
        "analysis": "Overstock Risk Analysis",
        "total_products_with_risk_data": len(data),
        "high_overstock_risk": len(high),
        "medium_overstock_risk": len(medium),
        "low_overstock_risk": len(low),
        "top_10_products": top_records(
            top,
            [
                "product_id",
                "product_category",
                "current_stock",
                "reorder_level",
                "overstock_risk"
            ]
        )
    }


# ==========================================
# 11. DEMAND FORECASTING
# ==========================================

def demand_forecasting():

    forecast = numeric("demand_forecast")
    actual = numeric("actual_demand")
    error = numeric("forecast_error")

    data = df.copy()
    data["demand_forecast"] = forecast

    top = data.dropna(
        subset=["demand_forecast"]
    ).nlargest(10, "demand_forecast")

    return {
        "analysis": "Demand Forecasting",
        "average_predicted_demand": safe_round(forecast.mean()),
        "average_actual_demand": safe_round(actual.mean()),
        "average_forecast_error": safe_round(error.mean()),
        "top_10_products_by_predicted_demand": top_records(
            top,
            [
                "product_id",
                "product_category",
                "demand_forecast",
                "actual_demand",
                "forecast_error"
            ]
        )
    }


# ==========================================
# 12. SUPPLIER PERFORMANCE
# ==========================================

def supplier_performance():

    if "supplier_id" not in df.columns:
        return {
            "analysis": "Supplier Performance Analysis",
            "error": "supplier_id column unavailable"
        }

    data = df.copy()

    data["supplier_rating"] = numeric("supplier_rating")
    data["on_time_delivery_rate"] = numeric("on_time_delivery_rate")
    data["lead_time_days"] = numeric("lead_time_days")

    performance = data.groupby("supplier_id").agg(
        average_rating=("supplier_rating", "mean"),
        on_time_delivery=("on_time_delivery_rate", "mean"),
        average_lead_time=("lead_time_days", "mean"),
        total_products=("product_id", "count")
    ).reset_index()

    performance = performance.sort_values(
        by="average_rating",
        ascending=False
    )

    return {
        "analysis": "Supplier Performance Analysis",
        "total_suppliers": int(
            performance["supplier_id"].nunique()
        ),
        "average_supplier_rating": safe_round(
            data["supplier_rating"].mean()
        ),
        "average_on_time_delivery_rate": safe_round(
            data["on_time_delivery_rate"].mean()
        ),
        "average_lead_time_days": safe_round(
            data["lead_time_days"].mean()
        ),
        "top_10_suppliers": top_records(
            performance,
            [
                "supplier_id",
                "average_rating",
                "on_time_delivery",
                "average_lead_time",
                "total_products"
            ]
        )
    }


# ==========================================
# 13. WAREHOUSE OPTIMIZATION
# ==========================================

def warehouse_optimization():

    required = [
        "warehouse_id",
        "warehouse_location"
    ]

    missing = [
        col for col in required
        if col not in df.columns
    ]

    if missing:
        return {
            "analysis": "Warehouse Optimization",
            "error": f"Missing columns: {missing}"
        }

    data = df.copy()

    data["storage_capacity"] = numeric("storage_capacity")
    data["utilization_rate"] = numeric("utilization_rate")
    data["current_stock"] = numeric("current_stock")

    summary = data.groupby(
        ["warehouse_id", "warehouse_location"]
    ).agg(
        total_products=("product_id", "count"),
        average_utilization=("utilization_rate", "mean"),
        total_storage_capacity=("storage_capacity", "sum"),
        total_current_stock=("current_stock", "sum")
    ).reset_index()

    summary = summary.sort_values(
        by="average_utilization",
        ascending=False
    )

    return {
        "analysis": "Warehouse Optimization",
        "total_warehouses": int(
            summary["warehouse_id"].nunique()
        ),
        "average_warehouse_utilization": safe_round(
            data["utilization_rate"].mean()
        ),
        "warehouse_summary": top_records(
            summary,
            [
                "warehouse_id",
                "warehouse_location",
                "total_products",
                "average_utilization",
                "total_storage_capacity",
                "total_current_stock"
            ],
            limit=20
        )
    }


# ==========================================
# 14. BUSINESS INSIGHTS AND RECOMMENDATIONS
# ==========================================

def business_insights():

    stock = numeric("current_stock")
    reorder = numeric("reorder_level")
    stockout = numeric("stockout_risk")
    overstock = numeric("overstock_risk")

    rating = numeric("supplier_rating")
    delivery = numeric("on_time_delivery_rate")
    lead_time = numeric("lead_time_days")
    utilization = numeric("utilization_rate")

    forecast = numeric("demand_forecast")
    actual = numeric("actual_demand")

    low_stock_count = int((stock <= reorder).sum())
    high_stockout_count = int((stockout >= 70).sum())
    high_overstock_count = int((overstock >= 70).sum())

    average_rating = rating.mean()
    average_delivery = delivery.mean()
    average_lead_time = lead_time.mean()
    average_utilization = utilization.mean()

    average_forecast_error = (
        forecast - actual
    ).abs().mean()

    recommendations = []

    if low_stock_count > 0:
        recommendations.append(
            "Review low-stock products and plan replenishment."
        )

    if high_stockout_count > 0:
        recommendations.append(
            "Prioritize products with high stockout risk."
        )

    if high_overstock_count > 0:
        recommendations.append(
            "Review high overstock-risk products to reduce excess inventory."
        )

    if pd.notna(average_rating) and average_rating < 3:
        recommendations.append(
            "Evaluate low-rated suppliers."
        )
    else:
        recommendations.append(
            "Continue monitoring supplier ratings."
        )

    if pd.notna(average_delivery) and average_delivery < 80:
        recommendations.append(
            "Work with suppliers to improve on-time delivery."
        )

    if pd.notna(average_utilization) and average_utilization > 80:
        recommendations.append(
            "Review warehouse capacity and redistribute inventory."
        )

    recommendations.append(
        "Review demand forecasting errors and improve forecast accuracy."
    )

    return {
        "analysis": "Business Insights and Recommendations",
        "total_products": len(df),
        "low_stock_products": low_stock_count,
        "high_stockout_risk_products": high_stockout_count,
        "high_overstock_risk_products": high_overstock_count,
        "average_supplier_rating": safe_round(average_rating),
        "average_delivery_rate": safe_round(average_delivery),
        "average_lead_time_days": safe_round(average_lead_time),
        "average_warehouse_utilization": safe_round(average_utilization),
        "average_absolute_forecast_error": safe_round(
            average_forecast_error
        ),
        "recommendations": recommendations
    }


# ==========================================
# 15. ROLE-BASED ANALYTICS QUESTION ROUTER
# ==========================================

def run_analytics(question: str, role: str):

    q = question.lower().replace("-", " ").strip()

    # Admin: Full analytics access
    if role == "Admin":

        allowed_analytics = [
            ("total products", total_products),
            ("total records", total_products),
            ("how many products", total_products),
            ("number of products", total_products),
            ("total number of products", total_products),
            ("low stock", low_stock_analysis),
            ("normal stock", normal_stock_analysis),
            ("average supplier rating", average_supplier_rating),
            ("high risk supplier", high_risk_suppliers),
            ("inventory optimization", inventory_optimization),
            ("stockout risk", stockout_risk_analysis),
            ("overstock risk", overstock_risk_analysis),
            ("demand forecast", demand_forecasting),
            ("demand forecasting", demand_forecasting),
            ("supplier performance", supplier_performance),
            ("warehouse optimization", warehouse_optimization),
            ("business insights", business_insights),
            ("business recommendations", business_insights),
            ("supply chain recommendations", business_insights)
        ]

    # Supply Chain Manager: Full analytics access
    elif role == "Supply Chain Manager":

        allowed_analytics = [
            ("total products", total_products),
            ("total records", total_products),
            ("how many products", total_products),
            ("number of products", total_products),
            ("total number of products", total_products),
            ("low stock", low_stock_analysis),
            ("normal stock", normal_stock_analysis),
            ("average supplier rating", average_supplier_rating),
            ("high risk supplier", high_risk_suppliers),
            ("inventory optimization", inventory_optimization),
            ("stockout risk", stockout_risk_analysis),
            ("overstock risk", overstock_risk_analysis),
            ("demand forecast", demand_forecasting),
            ("demand forecasting", demand_forecasting),
            ("supplier performance", supplier_performance),
            ("warehouse optimization", warehouse_optimization),
            ("business insights", business_insights),
            ("business recommendations", business_insights),
            ("supply chain recommendations", business_insights)
        ]

    # Inventory Manager: Inventory analytics only
    elif role == "Inventory Manager":

        allowed_analytics = [
            ("low stock", low_stock_analysis),
            ("normal stock", normal_stock_analysis),
            ("inventory optimization", inventory_optimization),
            ("stockout risk", stockout_risk_analysis),
            ("overstock risk", overstock_risk_analysis),
            ("warehouse optimization", warehouse_optimization)
        ]

    # Procurement Manager: Supplier analytics only
    elif role == "Procurement Manager":

        allowed_analytics = [
            ("average supplier rating", average_supplier_rating),
            ("high risk supplier", high_risk_suppliers),
            ("supplier performance", supplier_performance)
        ]

    else:
        return None

    # Match question with analytics allowed for this role
    for term, analytics_function in allowed_analytics:
        if term in q:
            return analytics_function()

    # No permitted analytics match: continue to role-based RAG
    return None
