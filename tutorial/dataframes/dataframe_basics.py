"""
dataframe_basics.py: DataFrame essentials: create, read CSV, inspect,
filter, aggregate, query with SQL, join, and convert to/from RDDs.

usage: spark-submit dataframe_basics.py
"""
from pathlib import Path

from pyspark.sql import Row, SparkSession
from pyspark.sql import functions as F

DATA = Path(__file__).resolve().parents[2] / "data"

spark = SparkSession.builder.appName("dataframe-basics").getOrCreate()

# 1. create a DataFrame from a Python collection
data = [("alex", 20, 12000), ("jane", 30, 45000), ("rafa", 40, 56000),
        ("ted", 30, 145000), ("xo2", 10, 1332000), ("mary", 44, 555000)]
df = spark.createDataFrame(data, ["name", "age", "salary"])
print("df =", df)
df.printSchema()
df.show()
print("df.count() =", df.count())

# 2. read a CSV file with a header; let Spark infer the column types
emps = spark.read.csv(str(DATA / "emps_with_header.csv"), header=True, inferSchema=True)
emps.printSchema()
emps.show()

# 3. select, filter, and derive columns
emps.filter(F.col("salary") > 55000) \
    .select("name", "dept", "salary", F.round(F.col("salary") * 1.10, 2).alias("raised")) \
    .orderBy("salary") \
    .show()

# 4. aggregate per department
emps.groupBy("dept") \
    .agg(F.count("*").alias("count"),
         F.round(F.avg("salary"), 2).alias("avg_salary"),
         F.max("salary").alias("max_salary")) \
    .orderBy("dept") \
    .show()

# 5. SQL: register the DataFrame as a temporary view
#    (registerTempTable() was removed in Spark 4: use createOrReplaceTempView())
emps.createOrReplaceTempView("emp_table")
spark.sql("SELECT name, salary FROM emp_table WHERE salary > 55000 ORDER BY salary DESC").show()

# 6. join with a second DataFrame
depts = spark.createDataFrame([("SALES", "Building-1"), ("SOFTWARE", "Building-2")],
                              ["dept", "location"])
emps.join(depts, on="dept").select("id", "name", "dept", "location").orderBy("id").show()

# 7. DataFrame -> RDD of Row objects, and RDD -> DataFrame
rdd = emps.rdd
print("emps.rdd.take(2) =", rdd.take(2))
pairs = rdd.map(lambda row: (row.dept, row.salary)).reduceByKey(lambda x, y: x + y)
print("total salary per dept (RDD) =", sorted(pairs.collect()))

totals = spark.createDataFrame(pairs.map(lambda kv: Row(dept=kv[0], total=kv[1])))
totals.orderBy("dept").show()

spark.stop()
