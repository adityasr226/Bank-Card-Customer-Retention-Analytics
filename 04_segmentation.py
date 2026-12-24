"""Risk segmentation in SQL (DuckDB). Run after step 3: python 04_segmentation.py"""
import duckdb
duckdb.sql("CREATE TABLE churn_scores AS SELECT * FROM 'scores.csv'")
duckdb.sql("""
SELECT risk_band, COUNT(*) AS customers, AVG(churned) AS churn_rate
FROM churn_scores GROUP BY risk_band ORDER BY churn_rate DESC
""").show()
duckdb.sql("""
COPY (
  SELECT customer_id, monthly_spend, churn_prob FROM churn_scores
  WHERE risk_band = 'High' AND monthly_spend IS NOT NULL
  QUALIFY ROW_NUMBER() OVER (ORDER BY monthly_spend * churn_prob DESC) <= 100
) TO 'priority_customers.csv' (HEADER)
""")
print("Saved priority_customers.csv")
