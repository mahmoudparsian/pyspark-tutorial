# Starting and Stopping a SparkSession

A `SparkSession` is the entry point to Spark: it holds the
`SparkContext` (`spark.sparkContext`), which talks to the cluster.

* `SparkSession.builder...getOrCreate()` returns the active session, or
  creates one.
* `spark.stop()` stops the underlying `SparkContext`: Spark releases the
  executors, the web UI goes away, and the session can no longer run
  anything. Call it at the end of every program (`spark-submit` also
  stops the session when the program ends).

**`stop()` does not delete the Python variable.** After `spark.stop()`,
`spark` is still a `SparkSession` object (`print(spark)` works), but any
operation that needs Spark fails. To work again, call
`SparkSession.builder.getOrCreate()`, which creates a **new** session.

In Spark 2.x, some operations that only touch the catalog, such as
`spark.sql("show tables")`, still appeared to work after `stop()`, as
asked in [issue #3](https://github.com/mahmoudparsian/pyspark-tutorial/issues/3).
The session *was* stopped; the next action (`show()`, `collect()`, ...)
would have failed. In Spark 4.3.0 the call fails right away, as the
output below shows.

```bash
spark-submit tutorial/spark-session/spark_session.py
```

<!-- code: spark_session.py -->
```python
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
```
<!-- /code -->

<!-- output: spark_session.py -->
```text
spark.version = 4.3.0
count = 5

after spark.stop():
  spark.sql("show tables")         failed: Py4JJavaError
  spark.range(5).count()           failed: AttributeError
  sc.parallelize([1, 2]).count()   failed: AttributeError

new session: True | count = 5
inside with-block: count = 5
after with-block: the session is stopped: AttributeError
```
<!-- /output -->

A `with` block (step 4) is the safest pattern in scripts and notebooks:
the session is stopped even if the code inside raises an exception.
