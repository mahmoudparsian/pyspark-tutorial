# PySpark RDD Class Sessions (Archive)

Interactive `pyspark` sessions recorded in class, 2015&ndash;2022, about
RDD transformations and actions. They show real sessions, typos and
errors included &mdash; mistakes such as `rdd.colect()` or `rdd.rduce()`
were made (and fixed) live.

> **Archive notes.** Code lines that cannot run on Python 3 / Spark 4
> (for example `lambda (k, v): ...` and `print x`) were updated for
> Spark 4.3.0; outputs are from the original sessions (so Python 2
> sessions show `u'...'` strings). Input files were on the instructor's
> machine; equivalent sample files are in [`data/`](../../../data/README.md).
> For tested, up-to-date programs see the [main tutorial](../../../README.md).

| Date | Session | Recorded with | Topics |
|------|---------|---------------|--------|
| 2015-02-23 | [`pyspark-session-2015-02-23.txt`](pyspark-session-2015-02-23.txt) | Spark 1.2.0 / Python 2.6 | `textFile()`, `filter()`, `flatMap()`, `groupByKey()`, `saveAsTextFile()`, `map()`, `reduceByKey()` |
| 2015-03-13 | [`pyspark-session-2015-03-13.txt`](pyspark-session-2015-03-13.txt) | Spark 1.2.0 / Python 2.6 | `textFile()`, `flatMap()`, `map()`, `reduceByKey()`, `groupByKey()`, `saveAsTextFile()` |
| 2015-04-10 | [`pyspark-session-2015-04-10.txt`](pyspark-session-2015-04-10.txt) | Spark 1.3.0 / Python 2.6 | `textFile()`, `flatMap()`, `map()`, `reduceByKey()` |
| 2018-01-18 | [`pyspark-session-2018-01-18.txt`](pyspark-session-2018-01-18.txt) | Spark 2.2.1 / Python 2.7 | `textFile()`, `map()`, `flatMap()`, `groupByKey()`, `mapValues()`, `collectAsMap()`, `reduceByKey()` |
| 2018-04-12 | [`pyspark-session-2018-04-12.txt`](pyspark-session-2018-04-12.txt) | Spark 2.2.1 | `textFile()`, `map()`, `flatMap()`, `reduceByKey()`, `groupByKey()`, `mapValues()`, `lookup()` |
| 2018-10-02 | [`pyspark-session-2018-10-02.txt`](pyspark-session-2018-10-02.txt) | Spark 2.3.0 / Python 2.7 | `textFile()`, `flatMap()`, `map()`, `reduceByKey()` |
| 2018-10-09 | [`pyspark-session-2018-10-09.txt`](pyspark-session-2018-10-09.txt) | Spark 2.3.0 / Python 2.7 | `parallelize()`, `flatMap()`, `filter()`, `map()`, `reduce()`, `groupByKey()`, `mapValues()` |
| 2019-01-22 | [`pyspark-session-2019-01-22.txt`](pyspark-session-2019-01-22.txt) | Spark 2.4.0 / Python 3.7 | `textFile()`, `map()`, `flatMap()`, `reduceByKey()`, `saveAsTextFile()`, `groupByKey()`, `mapValues()` |
| 2019-01-30 | [`pyspark-session-2019-01-30.txt`](pyspark-session-2019-01-30.txt) | Spark 2.4.0 / Python 3.7 | `parallelize()`, `map()`, `flatMap()`, `reduce()` |
| 2019-04-16 | [`pyspark-session-2019-04-16.txt`](pyspark-session-2019-04-16.txt) | Spark 2.4.0 / Python 3.7 | `parallelize()`, `getNumPartitions()`, `map()`, `reduce()` |
| 2019-04-18 | [`pyspark-session-2019-04-18.txt`](pyspark-session-2019-04-18.txt) | Spark 2.4.0 / Python 3.7 | `textFile()`, `flatMap()`, `map()`, `reduceByKey()`, `filter()`, `groupByKey()`, `mapValues()` |
| 2019-04-26 | [`pyspark-session-2019-04-26.txt`](pyspark-session-2019-04-26.txt) | Spark 2.4.0 / Python 3.7 | `parallelize()`, `distinct()`, `map()`, `reduceByKey()`, `mapValues()` |
| 2019-05-09 | [`pyspark-session-2019-05-09.txt`](pyspark-session-2019-05-09.txt) | Spark 2.4.0 / Python 3.7 | `parallelize()`, `foreachPartition()`, `getNumPartitions()`, `mapPartitions()` |
| 2019-10-07 | [`pyspark-session_2019-10-07.txt`](pyspark-session_2019-10-07.txt) | Spark 2.4.4 / Python 3.7 | `textFile()`, `getNumPartitions()`, `saveAsTextFile()`, `parallelize()`, `flatMap()`, `map()`, `reduceByKey()` |
| 2019-10-09 | [`pyspark-session-2019-10-09.txt`](pyspark-session-2019-10-09.txt) | Spark 2.4.4 / Python 3.7 | `parallelize()`, `filter()`, `reduceByKey()`, `groupByKey()`, `map()` |
| 2019-10-16 | [`pyspark-session-2019-10-16.txt`](pyspark-session-2019-10-16.txt) | Spark 2.4.4 / Python 3.7 | `parallelize()`, `reduce()` |
| 2020-01-22 | [`pyspark-session-2020-01-22.txt`](pyspark-session-2020-01-22.txt) | Spark 2.4.4 / Python 3.7 | `parallelize()`, `filter()`, `reduce()`, `map()`, `groupByKey()`, `mapValues()` |
| 2020-01-24 | [`pyspark-session-2020-01-24.txt`](pyspark-session-2020-01-24.txt) | Spark 2.4.4 / Python 3.7 | `textFile()` |
| 2020-02-03 | [`pyspark-session-2020-02-03.txt`](pyspark-session-2020-02-03.txt) | Spark 2.4.4 / Python 3.7 | `parallelize()`, `mapPartitions()`, `getNumPartitions()`, `reduce()` |
| 2020-04-16 | [`pyspark-session-2020-04-16.txt`](pyspark-session-2020-04-16.txt) | Spark 2.4.4 / Python 3.7 | `textFile()`, `map()`, `flatMap()`, `reduceByKey()` |
| 2020-04-23 | [`pyspark-session-2020-04-23.txt`](pyspark-session-2020-04-23.txt) | Spark 2.4.4 / Python 3.7 | `parallelize()`, `map()`, `flatMap()`, `reduce()`, `reduceByKey()`, `groupByKey()`, `mapValues()` |
| 2020-07-01 | [`pyspark-session_2020-07-01.txt`](pyspark-session_2020-07-01.txt) | Spark 3.0.0 / Python 3.7 | `textFile()`, `map()`, `union()`, `parallelize()`, `filter()`, `reduce()` |
| 2020-07-06 | [`pyspark-session-2020-07-06-word-count.txt`](pyspark-session-2020-07-06-word-count.txt) | Spark 3.0.0 / Python 3.7 | `textFile()`, `map()`, `flatMap()`, `reduceByKey()`, `groupByKey()`, `mapValues()` |
| 2020-10-05 | [`pyspark-session-2020-10-05.txt`](pyspark-session-2020-10-05.txt) | Spark 3.0.0 / Python 3.7 | `parallelize()`, `reduce()`, `map()`, `textFile()`, `filter()` |
| 2020-10-07 | [`pyspark-session-2020-10-07.txt`](pyspark-session-2020-10-07.txt) | Spark 3.0.0 / Python 3.7 | `parallelize()`, `reduceByKey()`, `filter()`, `groupByKey()`, `mapValues()`, `map()`, `flatMap()` |
| 2020-10-12 | [`pyspark-session-2020-10-12.txt`](pyspark-session-2020-10-12.txt) | Spark 3.0.0 / Python 3.7 | `textFile()`, `union()`, `parallelize()`, `reduceByKey()`, `mapValues()` |
| 2020-10-15 | [`pyspark-session-2020-10-15.txt`](pyspark-session-2020-10-15.txt) | Spark 3.0.0 / Python 3.7 | `parallelize()`, `getNumPartitions()`, `foreachPartition()`, `map()`, `textFile()`, `groupByKey()`, `mapValues()`, `reduceByKey()` |
| 2020-10-19 | [`pyspark-session-2020-10-19.txt`](pyspark-session-2020-10-19.txt) | Spark 3.0.0 / Python 3.7 | `textFile()`, `getNumPartitions()`, `foreachPartition()`, `mapPartitions()`, `map()`, `reduce()` |
| 2021-01-19 | [`pyspark-session-2021-01-19.txt`](pyspark-session-2021-01-19.txt) | Spark 3.0.0 / Python 3.7 | `parallelize()`, `map()`, `createDataFrame()`, `printSchema()`, `reduceByKey()` |
| 2021-01-21 | [`pyspark-session-2021-01-21.ipynb`](pyspark-session-2021-01-21.ipynb) (notebook) |  | `parallelize()`, `map()`, `filter()`, `reduceByKey()`, `mapValues()`, `groupByKey()`, `distinct()` |
| 2021-01-26 | [`pyspark-session-2021-01-26.txt`](pyspark-session-2021-01-26.txt) | Spark 3.0.0 / Python 3.7 | `parallelize()`, `map()`, `flatMap()` |
| 2021-04-12 | [`pyspark-session-2021-04-12.txt`](pyspark-session-2021-04-12.txt) | Spark 3.1.1 / Python 3.7 | `parallelize()`, `reduce()`, `filter()`, `map()` |
| 2021-04-14 | [`pyspark-session-2021-04-14.txt`](pyspark-session-2021-04-14.txt) | Spark 3.1.1 / Python 3.7 | `textFile()`, `map()`, `flatMap()`, `groupByKey()`, `mapValues()`, `reduceByKey()`, `getNumPartitions()`, `parallelize()`, `filter()` |
| 2021-04-19 | [`pyspark-session-2021-04-19.txt`](pyspark-session-2021-04-19.txt) | Spark 3.1.1 / Python 3.7 | `parallelize()`, `map()`, `mapValues()`, `flatMap()` |
| 2021-04-21 | [`pyspark-session-2021-04-21-mapPartitions.txt`](pyspark-session-2021-04-21-mapPartitions.txt) | Spark 3.1.1 / Python 3.7 | `parallelize()`, `getNumPartitions()`, `foreachPartition()`, `mapPartitions()`, `reduce()` |
| 2021-04-29 | [`pyspark-session-2021-04-29-min-max-avg.txt`](pyspark-session-2021-04-29-min-max-avg.txt) | Spark 3.1.1 / Python 3.7 | `parallelize()`, `map()`, `reduce()` |
| 2021-05-05 | [`pyspark-session-2021-05-05-join.txt`](pyspark-session-2021-05-05-join.txt) | Spark 3.1.1 / Python 3.7 | `parallelize()`, `join()`, `cartesian()` |
| 2021-10-06 | [`pyspark-session-2021-10-06.txt`](pyspark-session-2021-10-06.txt) | Spark 3.1.2 / Python 3.7 | `parallelize()`, `reduceByKey()`, `textFile()`, `map()`, `flatMap()`, `groupByKey()`, `mapValues()`, `filter()` |
| 2021-10-11 | [`pyspark-session-2021-10-11-filter-map-flatMap.txt`](pyspark-session-2021-10-11-filter-map-flatMap.txt) | Spark 3.1.2 / Python 3.7 | `parallelize()`, `filter()`, `flatMap()`, `map()` |
| 2021-10-20 | [`pyspark-session-2021-10-20-understanding-partitions.txt`](pyspark-session-2021-10-20-understanding-partitions.txt) | Spark 3.1.2 / Python 3.7 | `parallelize()`, `getNumPartitions()`, `foreachPartition()` |
| 2021-10-25 | [`pyspark-session-2021-10-25-RDD-join.txt`](pyspark-session-2021-10-25-RDD-join.txt) | Spark 2.4.5 / Python 3.7 | `parallelize()`, `join()` |
| 2022-04-12 | [`pyspark-session-2022-04-12.txt`](pyspark-session-2022-04-12.txt) | Spark 3.2.0 / Python 3.8 | `parallelize()`, `reduce()`, `filter()` |
| 2022-04-14 | [`pyspark-session-2022-04-14-mappers-and-filters-and-reduce.txt`](pyspark-session-2022-04-14-mappers-and-filters-and-reduce.txt) |  | `parallelize()`, `map()`, `filter()`, `reduce()` |
| 2022-04-19 | [`pyspark-session-2022-04-19-read-text-groupbykey-mapvalues-filter.txt`](pyspark-session-2022-04-19-read-text-groupbykey-mapvalues-filter.txt) | Spark 3.2.0 / Python 3.8 | `textFile()`, `getNumPartitions()`, `parallelize()`, `groupByKey()`, `mapValues()`, `filter()`, `flatMap()`, `map()` |
| &mdash; | [`combineByKey_example.txt`](combineByKey_example.txt) | Spark 2.4.4 / Python 3.7 | `parallelize()`, `combineByKey()` |
| &mdash; | [`count_min_max.py`](count_min_max.py) (program) |  | `textFile()`, `parallelize()`, `foreachPartition()`, `mapPartitions()`, `reduce()` |
| &mdash; | [`groupbykey_and_reducebykey_example.ipynb`](groupbykey_and_reducebykey_example.ipynb) (notebook) |  | `parallelize()`, `mapValues()`, `reduceByKey()`, `groupByKey()`, `sortBy()`, `map()` |
| &mdash; | [`understanding_partitions.txt`](understanding_partitions.txt) | Spark 2.4.0 / Python 3.7 | `parallelize()`, `getNumPartitions()`, `foreachPartition()` |
