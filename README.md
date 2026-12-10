# Global Freight & Logistics: ML Delivery Delay Control Tower

An end-to-end, supply chain and freight analytics project combining **Machine Learning (Python `scikit-learn`)**, **SQL Server (T-SQL)**, and **Power BI** to predict shipment delays before arrival and simulate penalty cost reductions.

![Freight Dashboard Preview]( Freight%20dashboard%20prevview.png)
## 1. Business Problem
Global freight and distribution operations lose millions of dollars annually to late deliveries, tight shipping-mode SLAs, and regional transit bottlenecks. Without predictive risk scoring, logistics teams only react *after* shipments miss delivery windows and incur penalty or demurrage costs.

## 2. Tech Stack & AI-Era Workflow
* **Python (Google Colab — `pandas` & `scikit-learn`):** Cleaned 180,519 global shipment records, engineered transit variance and delay penalty KPIs, and trained a **Random Forest Classifier** to predict late-delivery probability (`0%–100%`) prior to arrival.
* **SQL Server (SSMS 22 / T-SQL):** Queried ML risk tier exposure, benchmarked shipping-mode SLA failure rates, and identified top penalty-generating trade lanes and product categories.
* **Power BI Desktop:** Built a single-page executive control tower featuring an **AI Decomposition Tree**, an **ML Risk Tier Donut Breakdown**, and an interactive **What-If Carrier Shift Simulator (0%–50%)**.

## 3. Key Analytical Findings
* **Predictive ML Risk Segmentation:** Scored 180,519 shipments into three actionable tiers—flagging **63,013 High-Risk orders (34.91%, ≥70% delay probability)** accounting for **$12.82M in sales** and **$2.45M in estimated delay penalties**.
* **Shipping Mode SLA Bottlenecks:** Uncovered a **95.32% late-delivery rate** on *First Class* shipments (due to unrealistic 1-day transit targets) and **76.63% late rate** on *Second Class*, which generated the highest total penalty cost (**$1.75M**).
* **Regional & Category Exposure:** Identified **LATAM (Central America — $684.7K penalty)** and **Western Europe ($645.9K penalty)** as the highest-penalty trade lanes, with high-volume apparel/footwear categories (*Cleats*, *Men's Footwear*) driving the largest penalty totals.

## 4. Recommendations
* **Proactive Pre-Shipment Intervention:** Trigger automated operational alerts on shipments flagged as **High Risk (≥70%)** by the ML model to expedite dispatch or adjust customer ETA expectations early.
* **Re-Align First & Second Class SLAs:** Reallocate 20%–30% of volume from underperforming expedited lanes to more reliable hub routes demonstrated via the What-If Simulator to cut penalty exposure across top regions.
