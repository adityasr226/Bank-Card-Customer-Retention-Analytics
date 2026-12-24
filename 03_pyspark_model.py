"""Cleans data, trains a churn model, writes scores.csv. Run: spark-submit 03_pyspark_model.py"""
from pyspark.sql import SparkSession, functions as F
from pyspark.ml import Pipeline
from pyspark.ml.feature import Imputer, VectorAssembler
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.evaluation import BinaryClassificationEvaluator
from pyspark.ml.functions import vector_to_array

spark = SparkSession.builder.appName("retention").getOrCreate()
df = spark.read.csv("customers.csv", header=True, inferSchema=True).dropDuplicates(["customer_id"])
train, test = df.randomSplit([0.7, 0.3], seed=42)
cols = ["age", "tenure_months", "products", "monthly_spend", "txn_count", "complaints"]
model = Pipeline(stages=[
    Imputer(inputCols=["monthly_spend"], outputCols=["monthly_spend"], strategy="median"),
    VectorAssembler(inputCols=cols, outputCol="features"),
    LogisticRegression(labelCol="churned"),
]).fit(train)
auc = BinaryClassificationEvaluator(labelCol="churned").evaluate(model.transform(test))
print(f"Test ROC-AUC: {auc:.3f}")
scored = (model.transform(df)
  .withColumn("churn_prob", F.round(vector_to_array("probability")[1], 4))
  .withColumn("risk_band", F.when(F.col("churn_prob") >= .2, "High")
              .when(F.col("churn_prob") >= .1, "Medium").otherwise("Low")))
scored.select("customer_id", *cols, "churned", "churn_prob", "risk_band") \
      .toPandas().to_csv("scores.csv", index=False)
spark.stop()
