"""
spark_session.py: create, use, and stop a SparkSession, and see what
happens when a stopped session is used again.

usage: spark-submit spark_session.py
"""
from pyspark.sql import SparkSession


# 1. create (or get the existing) session; the SparkContext is inside it
spark = SparkSession.builder.appName("spark-session").getOrCreate()
sc = spark.sparkContext
print("spark.version =", spark.version)
print("count =", spark.range(5).count())

# 2. stop() stops the SparkContext: the executors and the web UI go away
spark.stop()
print("\nafter spark.stop():")

# the Python variable `spark` still exists -- stop() cannot delete it --
# but every operation that needs Spark now fails
for label, operation in [
    ('spark.sql("show tables")', lambda: spark.sql("show tables")),
    ("spark.range(5).count()", lambda: spark.range(5).count()),
    ("sc.parallelize([1, 2]).count()", lambda: sc.parallelize([1, 2]).count()),
]:
    try:
        operation()
        print(f"  {label:32} worked")
    except Exception as e:
        print(f"  {label:32} failed: {type(e).__name__}")

# 3. getOrCreate() after stop() builds a brand-new session
spark2 = SparkSession.builder.appName("spark-session-2").getOrCreate()
print("\nnew session:", spark2 is not spark, "| count =", spark2.range(5).count())
spark2.stop()

# 4. a `with` block stops the session automatically, even after an error
with SparkSession.builder.appName("spark-session-3").getOrCreate() as spark3:
    print("inside with-block: count =", spark3.range(5).count())
try:
    spark3.range(5).count()
except Exception as e:
    print("after with-block: the session is stopped:", type(e).__name__)
