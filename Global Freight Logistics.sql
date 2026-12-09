-- Executive Freight Overview & ML Risk Tier Breakdown
SELECT 
    ml_risk_tier,
    COUNT(*) AS total_shipments,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS pct_of_shipments,
    SUM(TRY_CAST(Sales AS DECIMAL(18,2))) AS total_sales_usd,
    SUM(TRY_CAST(estimated_penalty_usd AS DECIMAL(18,2))) AS total_penalty_usd,
    ROUND(AVG(TRY_CAST(ml_delay_prob_pct AS FLOAT)), 1) AS avg_ml_risk_score
FROM [scored_global_freight (1)]
GROUP BY ml_risk_tier
ORDER BY total_shipments DESC;

-- Shipping Mode Reliability & Delay Performance

SELECT 
    Shipping_Mode,
    COUNT(*) AS total_orders,
    SUM(CASE WHEN TRY_CAST(Late_delivery_risk AS INT) = 1 THEN 1 ELSE 0 END) AS late_orders,
    ROUND(SUM(CASE WHEN TRY_CAST(Late_delivery_risk AS INT) = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS actual_late_rate_pct,
    ROUND(AVG(TRY_CAST(transit_variance_days AS FLOAT)), 2) AS avg_variance_days,
    SUM(TRY_CAST(estimated_penalty_usd AS DECIMAL(18,2))) AS penalty_cost_usd
FROM [scored_global_freight (1)]
GROUP BY Shipping_Mode

--Top 10 High-Risk Global Trade Region

SELECT TOP 10
    Market,
    Order_Region,
    COUNT(*) AS total_shipments,
    SUM(CASE WHEN ml_risk_tier = 'High Risk (>=70%)' THEN 1 ELSE 0 END) AS ml_high_risk_shipments,
    ROUND(AVG(TRY_CAST(delay_days AS FLOAT)), 2) AS avg_delay_days,
    SUM(TRY_CAST(estimated_penalty_usd AS DECIMAL(18,2))) AS total_penalty_usd
FROM [scored_global_freight (1)]
GROUP BY Market, Order_Region
ORDER BY total_penalty_usd DESC;

-- Product Categories Most Vulnerable to Transit Delays

SELECT TOP 10
    Category_Name,
    COUNT(*) AS shipment_count,
    ROUND(SUM(CASE WHEN TRY_CAST(Late_delivery_risk AS INT) = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS late_rate_pct,
    SUM(TRY_CAST(estimated_penalty_usd AS DECIMAL(18,2))) AS total_penalty_usd,
    SUM(TRY_CAST(Order_Profit_Per_Order AS DECIMAL(18,2))) AS total_profit_usd
FROM [scored_global_freight (1)]
GROUP BY Category_Name
ORDER BY total_penalty_usd DESC;