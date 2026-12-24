-- Run first: hdfs dfs -mkdir -p /bank/raw && hdfs dfs -put customers.csv /bank/raw/
CREATE EXTERNAL TABLE IF NOT EXISTS customers_raw (
  customer_id BIGINT, age INT, tenure_months INT, products INT,
  monthly_spend DOUBLE, txn_count INT, complaints INT, churned INT)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ','
STORED AS TEXTFILE LOCATION '/bank/raw'
TBLPROPERTIES ('skip.header.line.count'='1');

-- Data quality check
SELECT COUNT(*) AS total_rows,
       COUNT(*) - COUNT(DISTINCT customer_id) AS duplicates,
       SUM(CASE WHEN monthly_spend IS NULL THEN 1 ELSE 0 END) AS missing_spend
FROM customers_raw;
