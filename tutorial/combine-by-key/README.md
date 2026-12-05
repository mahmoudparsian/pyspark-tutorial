# Aggregating by Key: `combineByKey()`

`combineByKey()` is the most general per-key aggregation in Spark:
`reduceByKey()`, `aggregateByKey()` and `foldByKey()` are special cases.
It turns an `RDD[(K, V)]` into an `RDD[(K, C)]`, where `C` (the
*combiner*) can be a different type than `V`. You provide three functions:

| Function | Type | Called when |
|----------|------|-------------|
| `createCombiner` | `V --> C` | the first value of a key is seen in a partition |
| `mergeValue` | `C, V --> C` | another value of that key is seen in the same partition |
| `mergeCombiners` | `C, C --> C` | combiners of the same key from different partitions meet |

* [Notes on `combineByKey()`, with a step-by-step trace](./spark-combineByKey.md)

## Example 1: average by key

The combiner is a `(sum, count)` pair; the average is `sum / count`.

```bash
spark-submit tutorial/combine-by-key/average_by_key.py
```

<!-- code: average_by_key.py -->
```python
"""
average_by_key.py: find the average value per key with combineByKey().

usage: spark-submit average_by_key.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("average-by-key").getOrCreate()
sc = spark.sparkContext

data = [("A", 2.0), ("A", 4.0), ("A", 9.0),
        ("B", 10.0), ("B", 20.0),
        ("Z", 3.0), ("Z", 5.0), ("Z", 8.0), ("Z", 12.0)]
rdd = sc.parallelize(data, 2)
print("partitions =", rdd.glom().collect())

# the combiner data structure C is a pair: (sum, count)
sum_count = rdd.combineByKey(
    lambda value: (value, 1),                       # createCombiner: V -> C
    lambda c, value: (c[0] + value, c[1] + 1),      # mergeValue:     C, V -> C
    lambda c1, c2: (c1[0] + c2[0], c1[1] + c2[1]),  # mergeCombiners: C, C -> C
)
print("(key, (sum, count)) =", sorted(sum_count.collect()))

# Python 3 does not allow `lambda (key, (total, count)): ...`,
# so use mapValues(), which only sees the value (total, count)
average_by_key = sum_count.mapValues(lambda c: c[0] / c[1])
print("average by key      =", dict(sorted(average_by_key.collectAsMap().items())))

spark.stop()
```
<!-- /code -->

<!-- output: average_by_key.py -->
```text
partitions = [[('A', 2.0), ('A', 4.0), ('A', 9.0), ('B', 10.0)], [('B', 20.0), ('Z', 3.0), ('Z', 5.0), ('Z', 8.0), ('Z', 12.0)]]
(key, (sum, count)) = [('A', (15.0, 3)), ('B', (30.0, 2)), ('Z', (28.0, 4))]
average by key      = {'A': 5.0, 'B': 15.0, 'Z': 7.0}
```
<!-- /output -->

## Example 2: mean and standard deviation by key

The combiner is a triplet `(sum(x), sum(x*x), count)`, which is enough
to compute the mean and the (population) standard deviation in a single
pass: `std_dev = sqrt(sum(x*x)/n - mean*mean)`.

```bash
spark-submit tutorial/combine-by-key/std_dev_by_key.py
```

<!-- code: std_dev_by_key.py -->
```python
"""
std_dev_by_key.py: find the mean and (population) standard deviation
per key in one pass with combineByKey().

usage: spark-submit std_dev_by_key.py
"""
import math

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("std-dev-by-key").getOrCreate()
sc = spark.sparkContext

data = [("A", 2.0), ("A", 4.0), ("A", 9.0),
        ("B", 10.0), ("B", 20.0),
        ("Z", 3.0), ("Z", 5.0), ("Z", 8.0), ("Z", 12.0)]
rdd = sc.parallelize(data)

# the combiner C is a triplet: (sum(x), sum(x*x), count)
sums = rdd.combineByKey(
    lambda x: (x, x * x, 1),
    lambda c, x: (c[0] + x, c[1] + x * x, c[2] + 1),
    lambda c1, c2: (c1[0] + c2[0], c1[1] + c2[1], c1[2] + c2[2]),
)
print("(key, (sum, sum_of_squares, count)) =", sorted(sums.collect()))

def mean_and_std_dev(c):
    sum_x, sum_x2, n = c
    mean = sum_x / n
    std_dev = math.sqrt(sum_x2 / n - mean * mean)
    return (mean, round(std_dev, 6))

mean_std = sums.mapValues(mean_and_std_dev)
print("(key, (mean, std_dev)):")
for row in sorted(mean_std.collect()):
    print("  ", row)

spark.stop()
```
<!-- /code -->

<!-- output: std_dev_by_key.py -->
```text
(key, (sum, sum_of_squares, count)) = [('A', (15.0, 101.0, 3)), ('B', (30.0, 500.0, 2)), ('Z', (28.0, 242.0, 4))]
(key, (mean, std_dev)):
   ('A', (5.0, 2.94392))
   ('B', (15.0, 5.0))
   ('Z', (7.0, 3.391165))
```
<!-- /output -->

## Original shell sessions

* [`combine-by-key.txt`](combine-by-key.txt) (Spark 1.2.0, Python 2)
* [`spark-combineByKey.txt`](spark-combineByKey.txt)
* [Mean and standard deviation session](standard_deviation_by_combineByKey.md) (Spark 1.6.1, Python 2.7)
