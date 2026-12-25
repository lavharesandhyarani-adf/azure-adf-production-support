# Databricks notebook source
# Configure paths in a sandbox with authorized storage access.
from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, StringType, DecimalType, TimestampType
from delta.tables import DeltaTable

for name in ("source_path", "target_path", "reject_path"):
    dbutils.widgets.text(name, "")
source, target, reject = [dbutils.widgets.get(n) for n in ("source_path", "target_path", "reject_path")]
if not all((source, target, reject)) or len({source, target, reject}) != 3:
    raise ValueError("Provide three distinct authorized paths")
schema = StructType([StructField("order_id", StringType()), StructField("customer_id", StringType()), StructField("amount", DecimalType(18,2)), StructField("updated_at", TimestampType())])
df = spark.read.option("header", True).option("mode", "FAILFAST").schema(schema).csv(source)
valid = F.col("order_id").isNotNull() & F.col("customer_id").isNotNull() & F.col("amount").isNotNull() & (F.col("amount") >= 0) & F.col("updated_at").isNotNull()
good = df.filter(valid)
bad = df.filter(~valid)
if good.groupBy("order_id").count().filter("count > 1").limit(1).count():
    raise ValueError("Duplicate order IDs in batch; investigate before merge")
# Use a dedicated reject path per batch for safe reruns.
bad.write.format("delta").mode("overwrite").save(reject)
if DeltaTable.isDeltaTable(spark, target):
    DeltaTable.forPath(spark, target).alias("t").merge(good.alias("s"), "t.order_id = s.order_id").whenMatchedUpdateAll(condition="s.updated_at >= t.updated_at").whenNotMatchedInsertAll().execute()
else:
    good.write.format("delta").mode("errorifexists").save(target)
print({"source": df.count(), "accepted": good.count(), "rejected": bad.count()})
