# Processing Whole Partitions: `mapPartitions()`

`mapPartitions(f)` is similar to `map()`, but `f` is called **once per
partition** (not once per element): it receives an iterator over the
elements of one partition and returns (or `yield`s) an iterable of
results.

```python
rdd.mapPartitions(f)    # f: Iterator[T] --> Iterable[U]
```

Use `mapPartitions()` when you want to extract some **condensed
information** from each partition. To find the minimum and maximum of
all numbers, `map()` would emit tons of intermediate values, but all you
need is two numbers. With `mapPartitions()` each partition emits only
its own `(min, max)`, and the final answer is computed from that tiny
list. Top-10 / bottom-10 work the same way: find the top-10 of every
partition, then the top-10 of those. It is also the right place for
expensive per-partition setup, such as opening a database connection
once per partition instead of once per element.

```bash
spark-submit tutorial/map-partitions/map_partitions.py
```

<!-- code: map_partitions.py -->
```python
"""
map_partitions.py: use mapPartitions() to summarize each partition
(sum, and min/max), then combine the small per-partition results.

usage: spark-submit map_partitions.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("map-partitions").getOrCreate()
sc = spark.sparkContext

# Example-1: sum of each partition
rdd = sc.parallelize([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3)
print("rdd.getNumPartitions() =", rdd.getNumPartitions())
print("rdd.glom().collect()   =", rdd.glom().collect())

# the function gets an iterator over ONE partition and must
# return (or yield) an iterable of results
def adder(iterator):
    yield sum(iterator)

print("partition sums         =", rdd.mapPartitions(adder).collect())

# Example-2: minimum and maximum
data = [10, 20, 3, 4, 5, 2, 2, 20, 20, 10]
rdd = sc.parallelize(data, 3)
print("\nrdd.glom().collect()   =", rdd.glom().collect())

def minmax(iterator):
    first_time = True
    for x in iterator:
        if first_time:
            min_value, max_value = x, x
            first_time = False
        else:
            min_value = min(x, min_value)
            max_value = max(x, max_value)
    # an empty partition contributes nothing
    return [] if first_time else [(min_value, max_value)]

minmax_list = rdd.mapPartitions(minmax).collect()
print("(min, max) per partition =", minmax_list)

# combine the per-partition results: one small list, not the whole data set
minimum = min(t[0] for t in minmax_list)
maximum = max(t[1] for t in minmax_list)
print("minimum =", minimum, " maximum =", maximum)

spark.stop()
```
<!-- /code -->

<!-- output: map_partitions.py -->
```text
rdd.getNumPartitions() = 3
rdd.glom().collect()   = [[1, 2, 3], [4, 5, 6], [7, 8, 9, 10]]
partition sums         = [6, 15, 34]

rdd.glom().collect()   = [[10, 20, 3], [4, 5, 2], [2, 20, 20, 10]]
(min, max) per partition = [(3, 20), (2, 5), (2, 20)]
minimum = 2  maximum = 20
```
<!-- /output -->

`glom()` turns each partition into a list; it is handy for seeing how
the data is split. (Spark slices a Python list into contiguous chunks,
so the partitions above are always the same.)

> **Note:** the function given to `mapPartitions()` must return an
> iterable. A function that only prints and returns `None` fails with
> `TypeError: 'NoneType' object is not iterable`; use `foreachPartition()`
> (an action) for side effects such as printing or writing to a database
> ([issue #7](https://github.com/mahmoudparsian/pyspark-tutorial/issues/7)).

## Original shell session

[`map-partitions-session.md`](map-partitions-session.md) is the original
version of this page (Spark 1.6.1, Python 2). It is kept for reference.
