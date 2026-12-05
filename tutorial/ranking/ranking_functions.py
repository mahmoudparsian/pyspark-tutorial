"""
ranking_functions.py: ranking (window) functions in PySpark:
rank(), dense_rank(), row_number(), percent_rank(), ntile(n), cume_dist().

Every example is computed twice -- with the DataFrame API and with the
equivalent SQL -- and the program stops if the two results differ.

usage: spark-submit ranking_functions.py
"""
from pyspark.sql import SparkSession
from pyspark.sql.window import Window
from pyspark.sql.functions import (col, count, cume_dist, dense_rank, lit,
                                   ntile, percent_rank, rank, row_number, when)

spark = SparkSession.builder.appName("ranking-functions").getOrCreate()


def section(name):
    """Mark the start of one example's output (see tools/sync_outputs.py)."""
    print(f"@@ {name}")


def same_as_sql(df, query):
    """Fail loudly if the DataFrame and the SQL query return different rows."""
    api_rows = sorted(map(tuple, df.collect()), key=str)
    sql_rows = sorted(map(tuple, spark.sql(query).collect()), key=str)
    assert api_rows == sql_rows, f"API and SQL differ:\n{api_rows}\n{sql_rows}"


# --8<-- [start:scores]
data = [(1, "Alice", 100),
        (2, "Bob", 200),
        (3, "Charlie", 200),
        (4, "David", 150)]
scores = spark.createDataFrame(data, ["id", "name", "score"])
scores.createOrReplaceTempView("scores")

# rank by score, highest first (one window over all rows: no partitionBy)
window_spec = Window.orderBy(col("score").desc())
# --8<-- [end:scores]

section("scores")
scores.show()

# ---------------------------------------------------------------------
# Example 1: rank(), dense_rank(), row_number() side by side
section("ex1")
# --8<-- [start:ex1]
df = (scores
      .withColumn("rank", rank().over(window_spec))
      .withColumn("dense_rank", dense_rank().over(window_spec))
      .withColumn("row_number", row_number().over(window_spec)))
df.orderBy("row_number").show()
# --8<-- [end:ex1]

# ---------------------------------------------------------------------
# Example 2: percent_rank(), ntile(3), cume_dist() side by side
section("ex2")
# --8<-- [start:ex2]
df = (scores
      .withColumn("rank", rank().over(window_spec))
      .withColumn("percent_rank", percent_rank().over(window_spec))
      .withColumn("ntile", ntile(3).over(window_spec))
      .withColumn("cume_dist", cume_dist().over(window_spec)))
df.orderBy(col("score").desc(), "id").show()
# --8<-- [end:ex2]

# ---------------------------------------------------------------------
# Examples 3-8: one function at a time, each with its SQL equivalent
one_at_a_time = [
    ("rank", rank(), "RANK() OVER (ORDER BY score DESC)"),
    ("dense_rank", dense_rank(), "DENSE_RANK() OVER (ORDER BY score DESC)"),
    ("row_number", row_number(), "ROW_NUMBER() OVER (ORDER BY score DESC)"),
    ("percent_rank", percent_rank(), "PERCENT_RANK() OVER (ORDER BY score DESC)"),
    ("ntile", ntile(3), "NTILE(3) OVER (ORDER BY score DESC)"),
    ("cume_dist", cume_dist(), "CUME_DIST() OVER (ORDER BY score DESC)"),
]
for name, function, sql_expr in one_at_a_time:
    section(name)
    df = scores.withColumn(name, function.over(window_spec))
    same_as_sql(df, f"SELECT id, name, score, {sql_expr} AS {name} FROM scores")
    df.orderBy(col("score").desc(), "id").show()

# ---------------------------------------------------------------------
# Examples 9-17: rank within groups (partitionBy) -- employees per department
def employees(rows, columns=("id", "name", "department", "salary")):
    df = spark.createDataFrame(rows, list(columns))
    df.createOrReplaceTempView("employees")
    return df


# --8<-- [start:dept-window]
# restart the ranking for every department; lowest salary first
dept_window = Window.partitionBy("department").orderBy("salary")
# --8<-- [end:dept-window]

# Example 9: row_number() per department
section("ex9-input")
# --8<-- [start:ex9-input]
emps = employees([(1, "John", "Sales", 5000),
                  (2, "Jane", "Sales", 6000),
                  (3, "Bob", "IT", 7000),
                  (4, "Alice", "IT", 5500)])
# --8<-- [end:ex9-input]
emps.show()
section("ex9")
# --8<-- [start:ex9]
df = emps.withColumn("row_num", row_number().over(dept_window))
# --8<-- [end:ex9]
same_as_sql(df, """SELECT *, ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary) AS row_num
                   FROM employees""")
df.orderBy("department", "row_num").show()

# Examples 10-11: rank() vs dense_rank() with a tie (Bob and Alice: 5500)
section("ex10-input")
# --8<-- [start:ex10-input]
emps = employees([(1, "John", "Sales", 5000),
                  (2, "Jane", "Sales", 6000),
                  (3, "Bob", "IT", 5500),
                  (4, "Alice", "IT", 5500),
                  (5, "Zoe", "IT", 8000)])
# --8<-- [end:ex10-input]
emps.show()
section("ex10")
# --8<-- [start:ex10]
df = (emps.withColumn("rank", rank().over(dept_window))
          .withColumn("dense_rank", dense_rank().over(dept_window)))
# --8<-- [end:ex10]
same_as_sql(df, """SELECT *, RANK()       OVER (PARTITION BY department ORDER BY salary) AS rank,
                             DENSE_RANK() OVER (PARTITION BY department ORDER BY salary) AS dense_rank
                   FROM employees""")
df.orderBy("department", "rank", "id").show()

# Examples 12-14: percent_rank(), ntile(2), cume_dist() per department
section("ex12-input")
# --8<-- [start:ex12-input]
emps = employees([(1, "John", "Sales", 4000),
                  (2, "Jane", "Sales", 5000),
                  (3, "Bob", "Sales", 6000),
                  (4, "Alice", "IT", 7000)])
# --8<-- [end:ex12-input]
emps.show()
section("ex12")
# --8<-- [start:ex12]
df = (emps.withColumn("percent_rank", percent_rank().over(dept_window))
          .withColumn("ntile", ntile(2).over(dept_window))
          .withColumn("cume_dist", cume_dist().over(dept_window)))
# --8<-- [end:ex12]
same_as_sql(df, """SELECT *, PERCENT_RANK() OVER (PARTITION BY department ORDER BY salary) AS percent_rank,
                             NTILE(2)       OVER (PARTITION BY department ORDER BY salary) AS ntile,
                             CUME_DIST()    OVER (PARTITION BY department ORDER BY salary) AS cume_dist
                   FROM employees""")
df.orderBy("department", "salary").show()

# Example 15: several ordering criteria (break salary ties by hire date)
section("ex15-input")
# --8<-- [start:ex15-input]
emps = employees([(1, "John", "Sales", 5000, "2020-01-15"),
                  (2, "Jane", "Sales", 5000, "2019-03-10"),
                  (3, "Bob", "IT", 7000, "2021-02-20"),
                  (4, "Alice", "IT", 5500, "2020-11-05")],
                 columns=("id", "name", "department", "salary", "hire_date"))
# --8<-- [end:ex15-input]
emps.show()
section("ex15")
# --8<-- [start:ex15]
complex_window = (Window.partitionBy("department")
                        .orderBy(col("salary").desc(), col("hire_date").asc()))
df = emps.withColumn("complex_rank", row_number().over(complex_window))
# --8<-- [end:ex15]
same_as_sql(df, """SELECT *, ROW_NUMBER() OVER (PARTITION BY department
                                                ORDER BY salary DESC, hire_date ASC) AS complex_rank
                   FROM employees""")
df.orderBy("department", "complex_rank").show()

# Example 16: rank divided by the size of the department
emps = employees([(1, "John", "Sales", 5000),
                  (2, "Jane", "Sales", 6000),
                  (3, "Bob", "IT", 7000),
                  (4, "Alice", "IT", 5500)])
section("ex16")
# --8<-- [start:ex16]
window_with_size = Window.partitionBy("department")
df = (emps.withColumn("dept_size", count(lit(1)).over(window_with_size))
          .withColumn("size_adjusted_rank", rank().over(dept_window) / col("dept_size")))
# --8<-- [end:ex16]
same_as_sql(df, """SELECT *, COUNT(*) OVER (PARTITION BY department) AS dept_size,
                             RANK() OVER (PARTITION BY department ORDER BY salary)
                               / COUNT(*) OVER (PARTITION BY department) AS size_adjusted_rank
                   FROM employees""")
df.orderBy("department", "salary").show()

# Example 17: conditional ranking: rank active employees only
section("ex17-input")
# --8<-- [start:ex17-input]
emps = employees([(1, "John", "Sales", 5000, True),
                  (2, "Jane", "Sales", 6000, False),
                  (3, "Bob", "IT", 7000, True),
                  (4, "Alice", "IT", 5500, True),
                  (5, "Mike", "Sales", 7000, True)],
                 columns=("id", "name", "department", "salary", "is_active"))
# --8<-- [end:ex17-input]
emps.show()
section("ex17")
# --8<-- [start:ex17]
# (a) rank everyone, then blank out the inactive rows: gaps remain (Mike = 3)
df_a = emps.withColumn("conditional_rank",
                       when(col("is_active"), rank().over(dept_window)))
# (b) filter first, then rank: no gaps (Mike = 2)
df_b = (emps.filter(col("is_active"))
            .withColumn("active_rank", rank().over(dept_window)))
# --8<-- [end:ex17]
same_as_sql(df_a, """SELECT *, CASE WHEN is_active
                                    THEN RANK() OVER (PARTITION BY department ORDER BY salary)
                               END AS conditional_rank
                     FROM employees""")
same_as_sql(df_b, """SELECT *, RANK() OVER (PARTITION BY department ORDER BY salary) AS active_rank
                     FROM employees WHERE is_active""")
df_a.orderBy("department", "salary").show()
df_b.orderBy("department", "salary").show()

spark.stop()
