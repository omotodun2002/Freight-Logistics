import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from google.colab import files

# 1. Load dataset with latin1 encoding (prevents special-character crash)
df = pd.read_csv("DataCoSupplyChainDataset.csv", encoding="latin1")
print(f"Loaded {len(df):,} rows and {len(df.columns)} columns.")

# 2. Select only supply-chain, freight & financial columns (drop PII/passwords/emails)
keep_cols = [
    "Order Id", "order date (DateOrders)", "shipping date (DateOrders)",
    "Shipping Mode", "Market", "Order Region", "Order Country", "Order City",
    "Category Name", "Department Name", "Sales", "Order Profit Per Order",
    "Order Item Quantity", "Days for shipping (real)", "Days for shipment (scheduled)",
    "Delivery Status", "Late_delivery_risk"
]
df = df[keep_cols].copy()

# 3. Engineer Freight & Delay KPIs
df["transit_variance_days"] = df["Days for shipping (real)"] - df["Days for shipment (scheduled)"]
df["delay_days"] = df["transit_variance_days"].clip(lower=0)
# Simulated demurrage/expediting penalty ($25/day per delayed order)
df["estimated_penalty_usd"] = df["delay_days"] * 25

# 4. Prepare Features for Machine Learning (Predict Late Delivery Before Arrival)
features = ["Shipping Mode", "Market", "Order Region", "Category Name", "Order Item Quantity", "Days for shipment (scheduled)"]
X = pd.get_dummies(df[features], drop_first=True)
y = df["Late_delivery_risk"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Random Forest Classifier
rf = RandomForestClassifier(n_estimators=50, max_depth=10, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)

# Evaluate Model Accuracy & Top Delay Drivers
preds = rf.predict(X_test)
print(f"\nModel Accuracy: {accuracy_score(y_test, preds)*100:.2f}%")

importances = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\nTop 5 Drivers of Freight & Delivery Delays:")
print(importances.head(5))

# 5. Score Every Shipment with ML Delay Probability (0% to 100%)
df["ml_delay_prob_pct"] = np.round(rf.predict_proba(X)[:, 1] * 100, 1)
df["ml_risk_tier"] = np.where(
    df["ml_delay_prob_pct"] >= 70, "High Risk (>=70%)",
    np.where(df["ml_delay_prob_pct"] >= 40, "Medium Risk (40-69%)", "Low Risk (<40%)")
)

# 6. Export clean, scored dataset (keeps file compact & fast for SQL and Power BI)
output_file = "scored_global_freight.csv"
df.to_csv(output_file, index=False)
print(f"\nSaved {output_file} ({len(df):,} rows). Downloading now...")
files.download(output_file)
