-- Access: External Data > Text File > import scores.csv as table "scores", then SQL View
SELECT risk_band, COUNT(*) AS customers, AVG(monthly_spend) AS avg_spend, SUM(complaints) AS total_complaints
FROM scores
GROUP BY risk_band;
