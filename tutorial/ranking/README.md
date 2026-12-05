# Ranking Functions in PySpark

Ranking functions are important in SQL: they are used in OLAP queries
for data warehousing. They are typically used with **DataFrames**
rather than RDDs: PySpark provides built-in ranking functions such as
`rank()`, `dense_rank()`, and `row_number()` that work within
**window specifications**.

A window specification says which rows are ranked together and in what
order:

```python
from pyspark.sql.window import Window

Window.orderBy(col("score").desc())                       # one ranking over all rows
Window.partitionBy("department").orderBy("salary")        # a separate ranking per department
```

| Function | Description | Ties (same value) |
|----------|-------------|-------------------|
| `rank()` | rank, with **gaps** after ties (1, 1, 3, 4) | same rank |
| `dense_rank()` | rank **without gaps** (1, 1, 2, 3) | same rank |
| `row_number()` | unique sequential number (1, 2, 3, 4) | different numbers |
| `percent_rank()` | relative rank: `(rank - 1) / (rows - 1)`, from 0.0 to 1.0 | same value |
| `ntile(n)` | splits the rows into `n` groups of (almost) equal size | may differ |
| `cume_dist()` | fraction of rows with a value `<=` the current row's | same value |

Every example below comes from [`ranking_functions.py`](ranking_functions.py).
The program also runs each **SQL equivalent** and checks that it returns
exactly the same rows.

```bash
spark-submit tutorial/ranking/ranking_functions.py
```

> **Why not RDDs?** RDDs are low-level and have no built-in ranking
> functions. You would need to implement ranking yourself with
> `sortBy()` and `zipWithIndex()` (see [adding indices](../add-indices/README.md)),
> which is more work and less efficient than DataFrames.

---

## Sample data: scores

<!-- code: ranking_functions.py#scores -->
```python
data = [(1, "Alice", 100),
        (2, "Bob", 200),
        (3, "Charlie", 200),
        (4, "David", 150)]
scores = spark.createDataFrame(data, ["id", "name", "score"])
scores.createOrReplaceTempView("scores")

# rank by score, highest first (one window over all rows: no partitionBy)
window_spec = Window.orderBy(col("score").desc())
```
<!-- /code -->

<!-- output: ranking_functions.py#scores -->
```text
+---+-------+-----+
| id|   name|score|
+---+-------+-----+
|  1|  Alice|  100|
|  2|    Bob|  200|
|  3|Charlie|  200|
|  4|  David|  150|
+---+-------+-----+
```
<!-- /output -->

> A window without `partitionBy()` moves all rows into one partition
> (Spark logs a warning). That is fine for small data, such as a final
> top-N, but not for big tables.

## Example 1: `rank()`, `dense_rank()`, `row_number()`

<!-- code: ranking_functions.py#ex1 -->
```python
df = (scores
      .withColumn("rank", rank().over(window_spec))
      .withColumn("dense_rank", dense_rank().over(window_spec))
      .withColumn("row_number", row_number().over(window_spec)))
df.orderBy("row_number").show()
```
<!-- /code -->

<!-- output: ranking_functions.py#ex1 -->
```text
+---+-------+-----+----+----------+----------+
| id|   name|score|rank|dense_rank|row_number|
+---+-------+-----+----+----------+----------+
|  2|    Bob|  200|   1|         1|         1|
|  3|Charlie|  200|   1|         1|         2|
|  4|  David|  150|   3|         2|         3|
|  1|  Alice|  100|   4|         3|         4|
+---+-------+-----+----+----------+----------+
```
<!-- /output -->

Bob and Charlie tie at 200: `rank()` gives both 1 and skips 2,
`dense_rank()` gives both 1 and continues with 2, and `row_number()`
numbers them 1 and 2 (in an arbitrary order for ties).

## Example 2: `percent_rank()`, `ntile()`, `cume_dist()`

<!-- code: ranking_functions.py#ex2 -->
```python
df = (scores
      .withColumn("rank", rank().over(window_spec))
      .withColumn("percent_rank", percent_rank().over(window_spec))
      .withColumn("ntile", ntile(3).over(window_spec))
      .withColumn("cume_dist", cume_dist().over(window_spec)))
df.orderBy(col("score").desc(), "id").show()
```
<!-- /code -->

<!-- output: ranking_functions.py#ex2 -->
```text
+---+-------+-----+----+------------------+-----+---------+
| id|   name|score|rank|      percent_rank|ntile|cume_dist|
+---+-------+-----+----+------------------+-----+---------+
|  2|    Bob|  200|   1|               0.0|    1|      0.5|
|  3|Charlie|  200|   1|               0.0|    1|      0.5|
|  4|  David|  150|   3|0.6666666666666666|    2|     0.75|
|  1|  Alice|  100|   4|               1.0|    3|      1.0|
+---+-------+-----+----+------------------+-----+---------+
```
<!-- /output -->

* `percent_rank` = `(rank - 1) / (4 - 1)`: David = (3 - 1) / 3 = 0.667.
* `ntile(3)` splits 4 rows into groups of sizes 2, 1, 1.
* `cume_dist` = rows with score `>=` the current one (ordering is
  descending) / 4: Bob and Charlie = 2/4 = 0.5.

## Examples 3-8: one function at a time, with SQL

The same `scores` data and `window_spec`. Each DataFrame expression is
followed by its SQL equivalent (`scores` is a temporary view).

### Example 3: `rank()`

Ranks rows, leaving gaps when there are ties.

```python
df = scores.withColumn("rank", rank().over(window_spec))
```

```sql
SELECT id, name, score, RANK() OVER (ORDER BY score DESC) AS rank
FROM scores;
```

<!-- output: ranking_functions.py#rank -->
```text
+---+-------+-----+----+
| id|   name|score|rank|
+---+-------+-----+----+
|  2|    Bob|  200|   1|
|  3|Charlie|  200|   1|
|  4|  David|  150|   3|
|  1|  Alice|  100|   4|
+---+-------+-----+----+
```
<!-- /output -->

### Example 4: `dense_rank()`

Like `rank()`, but **without gaps**.

```python
df = scores.withColumn("dense_rank", dense_rank().over(window_spec))
```

```sql
SELECT id, name, score, DENSE_RANK() OVER (ORDER BY score DESC) AS dense_rank
FROM scores;
```

<!-- output: ranking_functions.py#dense_rank -->
```text
+---+-------+-----+----------+
| id|   name|score|dense_rank|
+---+-------+-----+----------+
|  2|    Bob|  200|         1|
|  3|Charlie|  200|         1|
|  4|  David|  150|         2|
|  1|  Alice|  100|         3|
+---+-------+-----+----------+
```
<!-- /output -->

### Example 5: `row_number()`

Assigns a **unique sequential number** to each row.

```python
df = scores.withColumn("row_number", row_number().over(window_spec))
```

```sql
SELECT id, name, score, ROW_NUMBER() OVER (ORDER BY score DESC) AS row_number
FROM scores;
```

<!-- output: ranking_functions.py#row_number -->
```text
+---+-------+-----+----------+
| id|   name|score|row_number|
+---+-------+-----+----------+
|  2|    Bob|  200|         1|
|  3|Charlie|  200|         2|
|  4|  David|  150|         3|
|  1|  Alice|  100|         4|
+---+-------+-----+----------+
```
<!-- /output -->

### Example 6: `percent_rank()`

The **relative rank** of a row: `(rank - 1) / (number of rows - 1)`.

```python
df = scores.withColumn("percent_rank", percent_rank().over(window_spec))
```

```sql
SELECT id, name, score, PERCENT_RANK() OVER (ORDER BY score DESC) AS percent_rank
FROM scores;
```

<!-- output: ranking_functions.py#percent_rank -->
```text
+---+-------+-----+------------------+
| id|   name|score|      percent_rank|
+---+-------+-----+------------------+
|  2|    Bob|  200|               0.0|
|  3|Charlie|  200|               0.0|
|  4|  David|  150|0.6666666666666666|
|  1|  Alice|  100|               1.0|
+---+-------+-----+------------------+
```
<!-- /output -->

### Example 7: `ntile(n)`

Divides the rows into **n groups** of (almost) equal size.

```python
df = scores.withColumn("ntile", ntile(3).over(window_spec))
```

```sql
SELECT id, name, score, NTILE(3) OVER (ORDER BY score DESC) AS ntile
FROM scores;
```

<!-- output: ranking_functions.py#ntile -->
```text
+---+-------+-----+-----+
| id|   name|score|ntile|
+---+-------+-----+-----+
|  2|    Bob|  200|    1|
|  3|Charlie|  200|    1|
|  4|  David|  150|    2|
|  1|  Alice|  100|    3|
+---+-------+-----+-----+
```
<!-- /output -->

### Example 8: `cume_dist()`

The **cumulative distribution**: the fraction of rows that come before
the current row or tie with it.

```python
df = scores.withColumn("cume_dist", cume_dist().over(window_spec))
```

```sql
SELECT id, name, score, CUME_DIST() OVER (ORDER BY score DESC) AS cume_dist
FROM scores;
```

<!-- output: ranking_functions.py#cume_dist -->
```text
+---+-------+-----+---------+
| id|   name|score|cume_dist|
+---+-------+-----+---------+
|  2|    Bob|  200|      0.5|
|  3|Charlie|  200|      0.5|
|  4|  David|  150|     0.75|
|  1|  Alice|  100|      1.0|
+---+-------+-----+---------+
```
<!-- /output -->

---

## Ranking within groups: `partitionBy()`

The remaining examples rank employees **within each department**. In
SQL this is `OVER (PARTITION BY department ORDER BY salary)`; each
example uses an `employees` temporary view.

<!-- code: ranking_functions.py#dept-window -->
```python
# restart the ranking for every department; lowest salary first
dept_window = Window.partitionBy("department").orderBy("salary")
```
<!-- /code -->

### Example 9: `row_number()` per department

<!-- code: ranking_functions.py#ex9-input -->
```python
emps = employees([(1, "John", "Sales", 5000),
                  (2, "Jane", "Sales", 6000),
                  (3, "Bob", "IT", 7000),
                  (4, "Alice", "IT", 5500)])
```
<!-- /code -->

<!-- output: ranking_functions.py#ex9-input -->
```text
+---+-----+----------+------+
| id| name|department|salary|
+---+-----+----------+------+
|  1| John|     Sales|  5000|
|  2| Jane|     Sales|  6000|
|  3|  Bob|        IT|  7000|
|  4|Alice|        IT|  5500|
+---+-----+----------+------+
```
<!-- /output -->

<!-- code: ranking_functions.py#ex9 -->
```python
df = emps.withColumn("row_num", row_number().over(dept_window))
```
<!-- /code -->

```sql
SELECT *, ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary) AS row_num
FROM employees;
```

<!-- output: ranking_functions.py#ex9 -->
```text
+---+-----+----------+------+-------+
| id| name|department|salary|row_num|
+---+-----+----------+------+-------+
|  4|Alice|        IT|  5500|      1|
|  3|  Bob|        IT|  7000|      2|
|  1| John|     Sales|  5000|      1|
|  2| Jane|     Sales|  6000|      2|
+---+-----+----------+------+-------+
```
<!-- /output -->

### Examples 10-11: `rank()` vs. `dense_rank()` with ties

Bob and Alice both earn 5500 in IT.

<!-- code: ranking_functions.py#ex10-input -->
```python
emps = employees([(1, "John", "Sales", 5000),
                  (2, "Jane", "Sales", 6000),
                  (3, "Bob", "IT", 5500),
                  (4, "Alice", "IT", 5500),
                  (5, "Zoe", "IT", 8000)])
```
<!-- /code -->

<!-- output: ranking_functions.py#ex10-input -->
```text
+---+-----+----------+------+
| id| name|department|salary|
+---+-----+----------+------+
|  1| John|     Sales|  5000|
|  2| Jane|     Sales|  6000|
|  3|  Bob|        IT|  5500|
|  4|Alice|        IT|  5500|
|  5|  Zoe|        IT|  8000|
+---+-----+----------+------+
```
<!-- /output -->

<!-- code: ranking_functions.py#ex10 -->
```python
df = (emps.withColumn("rank", rank().over(dept_window))
          .withColumn("dense_rank", dense_rank().over(dept_window)))
```
<!-- /code -->

```sql
SELECT *,
       RANK()       OVER (PARTITION BY department ORDER BY salary) AS rank,
       DENSE_RANK() OVER (PARTITION BY department ORDER BY salary) AS dense_rank
FROM employees;
```

<!-- output: ranking_functions.py#ex10 -->
```text
+---+-----+----------+------+----+----------+
| id| name|department|salary|rank|dense_rank|
+---+-----+----------+------+----+----------+
|  3|  Bob|        IT|  5500|   1|         1|
|  4|Alice|        IT|  5500|   1|         1|
|  5|  Zoe|        IT|  8000|   3|         2|
|  1| John|     Sales|  5000|   1|         1|
|  2| Jane|     Sales|  6000|   2|         2|
+---+-----+----------+------+----+----------+
```
<!-- /output -->

### Examples 12-14: `percent_rank()`, `ntile(2)`, `cume_dist()` per department

<!-- code: ranking_functions.py#ex12-input -->
```python
emps = employees([(1, "John", "Sales", 4000),
                  (2, "Jane", "Sales", 5000),
                  (3, "Bob", "Sales", 6000),
                  (4, "Alice", "IT", 7000)])
```
<!-- /code -->

<!-- output: ranking_functions.py#ex12-input -->
```text
+---+-----+----------+------+
| id| name|department|salary|
+---+-----+----------+------+
|  1| John|     Sales|  4000|
|  2| Jane|     Sales|  5000|
|  3|  Bob|     Sales|  6000|
|  4|Alice|        IT|  7000|
+---+-----+----------+------+
```
<!-- /output -->

<!-- code: ranking_functions.py#ex12 -->
```python
df = (emps.withColumn("percent_rank", percent_rank().over(dept_window))
          .withColumn("ntile", ntile(2).over(dept_window))
          .withColumn("cume_dist", cume_dist().over(dept_window)))
```
<!-- /code -->

```sql
SELECT *,
       PERCENT_RANK() OVER (PARTITION BY department ORDER BY salary) AS percent_rank,
       NTILE(2)       OVER (PARTITION BY department ORDER BY salary) AS ntile,
       CUME_DIST()    OVER (PARTITION BY department ORDER BY salary) AS cume_dist
FROM employees;
```

<!-- output: ranking_functions.py#ex12 -->
```text
+---+-----+----------+------+------------+-----+------------------+
| id| name|department|salary|percent_rank|ntile|         cume_dist|
+---+-----+----------+------+------------+-----+------------------+
|  4|Alice|        IT|  7000|         0.0|    1|               1.0|
|  1| John|     Sales|  4000|         0.0|    1|0.3333333333333333|
|  2| Jane|     Sales|  5000|         0.5|    1|0.6666666666666666|
|  3|  Bob|     Sales|  6000|         1.0|    2|               1.0|
+---+-----+----------+------+------------+-----+------------------+
```
<!-- /output -->

A department with a single row (IT) always gets `percent_rank` 0.0 and
`cume_dist` 1.0.

### Example 15: ranking with several ordering criteria

Jane and John earn the same salary; the earlier hire date wins.

<!-- code: ranking_functions.py#ex15-input -->
```python
emps = employees([(1, "John", "Sales", 5000, "2020-01-15"),
                  (2, "Jane", "Sales", 5000, "2019-03-10"),
                  (3, "Bob", "IT", 7000, "2021-02-20"),
                  (4, "Alice", "IT", 5500, "2020-11-05")],
                 columns=("id", "name", "department", "salary", "hire_date"))
```
<!-- /code -->

<!-- output: ranking_functions.py#ex15-input -->
```text
+---+-----+----------+------+----------+
| id| name|department|salary| hire_date|
+---+-----+----------+------+----------+
|  1| John|     Sales|  5000|2020-01-15|
|  2| Jane|     Sales|  5000|2019-03-10|
|  3|  Bob|        IT|  7000|2021-02-20|
|  4|Alice|        IT|  5500|2020-11-05|
+---+-----+----------+------+----------+
```
<!-- /output -->

<!-- code: ranking_functions.py#ex15 -->
```python
complex_window = (Window.partitionBy("department")
                        .orderBy(col("salary").desc(), col("hire_date").asc()))
df = emps.withColumn("complex_rank", row_number().over(complex_window))
```
<!-- /code -->

```sql
SELECT *,
       ROW_NUMBER() OVER (PARTITION BY department
                          ORDER BY salary DESC, hire_date ASC) AS complex_rank
FROM employees;
```

<!-- output: ranking_functions.py#ex15 -->
```text
+---+-----+----------+------+----------+------------+
| id| name|department|salary| hire_date|complex_rank|
+---+-----+----------+------+----------+------------+
|  3|  Bob|        IT|  7000|2021-02-20|           1|
|  4|Alice|        IT|  5500|2020-11-05|           2|
|  2| Jane|     Sales|  5000|2019-03-10|           1|
|  1| John|     Sales|  5000|2020-01-15|           2|
+---+-----+----------+------+----------+------------+
```
<!-- /output -->

### Example 16: rank relative to the department size

Uses the employees of Example 9. An aggregate such as `count()` can also
be used over a window; without `orderBy()`, it covers the whole partition.

<!-- code: ranking_functions.py#ex16 -->
```python
window_with_size = Window.partitionBy("department")
df = (emps.withColumn("dept_size", count(lit(1)).over(window_with_size))
          .withColumn("size_adjusted_rank", rank().over(dept_window) / col("dept_size")))
```
<!-- /code -->

```sql
SELECT *,
       COUNT(*) OVER (PARTITION BY department) AS dept_size,
       RANK()   OVER (PARTITION BY department ORDER BY salary)
         / COUNT(*) OVER (PARTITION BY department) AS size_adjusted_rank
FROM employees;
```

<!-- output: ranking_functions.py#ex16 -->
```text
+---+-----+----------+------+---------+------------------+
| id| name|department|salary|dept_size|size_adjusted_rank|
+---+-----+----------+------+---------+------------------+
|  4|Alice|        IT|  5500|        2|               0.5|
|  3|  Bob|        IT|  7000|        2|               1.0|
|  1| John|     Sales|  5000|        2|               0.5|
|  2| Jane|     Sales|  6000|        2|               1.0|
+---+-----+----------+------+---------+------------------+
```
<!-- /output -->

### Example 17: conditional ranking (active employees only)

<!-- code: ranking_functions.py#ex17-input -->
```python
emps = employees([(1, "John", "Sales", 5000, True),
                  (2, "Jane", "Sales", 6000, False),
                  (3, "Bob", "IT", 7000, True),
                  (4, "Alice", "IT", 5500, True),
                  (5, "Mike", "Sales", 7000, True)],
                 columns=("id", "name", "department", "salary", "is_active"))
```
<!-- /code -->

<!-- output: ranking_functions.py#ex17-input -->
```text
+---+-----+----------+------+---------+
| id| name|department|salary|is_active|
+---+-----+----------+------+---------+
|  1| John|     Sales|  5000|     true|
|  2| Jane|     Sales|  6000|    false|
|  3|  Bob|        IT|  7000|     true|
|  4|Alice|        IT|  5500|     true|
|  5| Mike|     Sales|  7000|     true|
+---+-----+----------+------+---------+
```
<!-- /output -->

There are two different questions here. (a) "Show the rank among all
employees, but only for active ones" keeps the gaps left by inactive
employees. (b) "Rank the active employees" filters first, so there are
no gaps.

<!-- code: ranking_functions.py#ex17 -->
```python
# (a) rank everyone, then blank out the inactive rows: gaps remain (Mike = 3)
df_a = emps.withColumn("conditional_rank",
                       when(col("is_active"), rank().over(dept_window)))
# (b) filter first, then rank: no gaps (Mike = 2)
df_b = (emps.filter(col("is_active"))
            .withColumn("active_rank", rank().over(dept_window)))
```
<!-- /code -->

```sql
-- (a)
SELECT *,
       CASE WHEN is_active
            THEN RANK() OVER (PARTITION BY department ORDER BY salary)
       END AS conditional_rank
FROM employees;

-- (b)
SELECT *, RANK() OVER (PARTITION BY department ORDER BY salary) AS active_rank
FROM employees
WHERE is_active;
```

<!-- output: ranking_functions.py#ex17 -->
```text
+---+-----+----------+------+---------+----------------+
| id| name|department|salary|is_active|conditional_rank|
+---+-----+----------+------+---------+----------------+
|  4|Alice|        IT|  5500|     true|               1|
|  3|  Bob|        IT|  7000|     true|               2|
|  1| John|     Sales|  5000|     true|               1|
|  2| Jane|     Sales|  6000|    false|            NULL|
|  5| Mike|     Sales|  7000|     true|               3|
+---+-----+----------+------+---------+----------------+

+---+-----+----------+------+---------+-----------+
| id| name|department|salary|is_active|active_rank|
+---+-----+----------+------+---------+-----------+
|  4|Alice|        IT|  5500|     true|          1|
|  3|  Bob|        IT|  7000|     true|          2|
|  1| John|     Sales|  5000|     true|          1|
|  5| Mike|     Sales|  7000|     true|          2|
+---+-----+----------+------+---------+-----------+
```
<!-- /output -->

---

## References

* [PySpark API: window functions](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/functions.html#window-functions)
* [Spark SQL: window functions](https://spark.apache.org/docs/latest/sql-ref-syntax-qry-select-window.html)
