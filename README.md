# PySpark Tutorial

[![Spark 4.3.0](https://img.shields.io/badge/Spark-4.3.0-E25A1C?logo=apachespark&logoColor=white)](https://spark.apache.org/releases/)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Java 17+](https://img.shields.io/badge/Java-17%2B-007396?logo=openjdk&logoColor=white)](https://adoptium.net/)
[![Tests](https://github.com/mahmoudparsian/pyspark-tutorial/actions/workflows/tests.yml/badge.svg)](https://github.com/mahmoudparsian/pyspark-tutorial/actions/workflows/tests.yml)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE.md)

**Basic distributed algorithms with PySpark, by example.**

* PySpark is the Python API for [Apache Spark](https://spark.apache.org/).
* The purpose of this tutorial is to provide basic distributed
  algorithms using PySpark.
* PySpark supports two types of data abstractions:
  * **RDDs** (Resilient Distributed Datasets): low-level, functional
    transformations such as `map()`, `filter()` and `reduceByKey()`;
  * **DataFrames**: distributed tables with named columns, queried with
    a DataFrame API or SQL.
* **Interactive mode:** the PySpark shell (`$SPARK_HOME/bin/pyspark`)
  is for learning, basic testing, and debugging.
* **Batch mode:** `$SPARK_HOME/bin/spark-submit` runs PySpark programs,
  for testing and production environments.

Every example is a **runnable program** with its **real output**, tested
on Spark 4.3.0.

> **Read it as a website:** <https://mahmoudparsian.github.io/pyspark-tutorial/>

---

## Quick start

```bash
git clone https://github.com/mahmoudparsian/pyspark-tutorial.git
cd pyspark-tutorial
pip install -r requirements.txt        # PySpark 4.3.0 (needs Java 17+)
spark-submit tutorial/wordcount/word_count.py
```

```text
input: words.txt
fox	4
crazy	3
is	3
jumped	2
smart	2
dog	1
fast	1
```

New to Spark? Start with [Download, Install, and Run PySpark](howto/download_install_run_spark.md)
and [Basics of PySpark](howto/README.md).

---

## Tutorials

### RDD basics

| Topic | You will learn |
|-------|----------------|
| [Basic mapping](tutorial/basic-map/README.md) | `map()`: transform every element |
| [Filtering](tutorial/basic-filter/README.md) | `filter()`: keep the elements you want |
| [Adding all elements](tutorial/basic-sum/README.md) | `fold()`, `reduce()`, `sum()` |
| [Multiplying all elements](tutorial/basic-multiply/README.md) | the zero value of `fold()` |
| [Finding the average](tutorial/basic-average/README.md) | the (sum, count) pattern |
| [Union](tutorial/basic-union/README.md) | `union()` then `reduceByKey()` |
| [Cartesian product](tutorial/cartesian/README.md) | `cartesian()` |
| [Splitting strings](tutorial/split-function/README.md) | `split()` with `map()` vs. `flatMap()` |
| [Processing whole partitions](tutorial/map-partitions/README.md) | `mapPartitions()`, `glom()` |

### Key-value pairs

| Topic | You will learn |
|-------|----------------|
| [Join of two relations R(K, V<sub>1</sub>), S(K, V<sub>2</sub>)](tutorial/basic-join/README.md) | `join()`, `leftOuterJoin()` |
| [Sorting](tutorial/basic-sort/README.md) | `sortByKey()` ascending/descending, `sortBy()` |
| [Adding indices](tutorial/add-indices/README.md) | `zipWithIndex()` |
| [Top-N and bottom-N](tutorial/top-N/README.md) | `takeOrdered()`, `top()` |
| [Average by key](tutorial/combine-by-key/README.md) | `combineByKey()`; mean and standard deviation in one pass |

### Algorithms

| Topic | You will learn |
|-------|----------------|
| [Classic word count](tutorial/wordcount/README.md) | `textFile()` &rarr; `flatMap()` &rarr; `map()` &rarr; `reduceByKey()` |
| [Frequency of bigrams](tutorial/bigrams/README.md) | counting pairs of adjacent words |
| [DNA base counting](tutorial/dna-basecount/README.md) | the in-mapper combiner design pattern; shipping Python modules |
| [Monoids: a design principle](https://github.com/mahmoudparsian/data-algorithms-with-spark/blob/master/wiki-spark/docs/monoid/README.md) | why `reduceByKey()` needs associative operations |

### DataFrames and SQL

| Topic | You will learn |
|-------|----------------|
| [DataFrame basics](tutorial/dataframes/README.md) | create, read CSV, filter, `groupBy()`, SQL, join, DataFrame &harr; RDD |
| [Ranking functions](tutorial/ranking/README.md) | `rank()`, `dense_rank()`, `row_number()`, `percent_rank()`, `ntile()`, `cume_dist()`, with SQL equivalents |
| [User-defined functions](tutorial/pyspark-udf/README.md) | a UDF returning a `MapType` |
| [Structured Streaming and Kafka](tutorial/structured-streaming/README.md) | `readStream`/`writeStream`; replacing `pyspark.streaming.kafka` |

### Class sessions (archive)

Interactive sessions recorded in class from 2015 to 2022, typos and all:

* [RDD sessions](tutorial/pyspark-examples/rdds/README.md) (48 sessions)
* [DataFrame sessions](tutorial/pyspark-examples/dataframes/README.md) (9 sessions)

### More

* [Basics of PySpark](howto/README.md)
* [Starting and stopping a SparkSession](tutorial/spark-session/README.md)
* [Download, install, and run PySpark](howto/download_install_run_spark.md)
* [How to minimize the verbosity of Spark](howto/minimize_verbosity.md)
* [Glossary: big data, MapReduce, Spark](https://github.com/mahmoudparsian/big-data-mapreduce-course/blob/master/slides/glossary/README.md)

---

## Requirements

| Software | Version |
|----------|---------|
| Apache Spark / PySpark | 4.3.0 |
| Java (JDK) | 17, 21, or 25 |
| Python | 3.11 or later |

```bash
pip install -r requirements.txt     # installs pyspark==4.3.0
```

or download Spark from <https://spark.apache.org/downloads.html> and use
`$SPARK_HOME/bin/spark-submit`. Sample input files are in [`data/`](data/README.md).

## How the examples are tested

The code and output blocks in the tutorial pages are generated, not
typed: [`tools/sync_outputs.py`](tools/sync_outputs.py) runs every
program with `spark-submit` and writes its source code and output into
the page. On every push, a [GitHub Actions workflow](https://github.com/mahmoudparsian/pyspark-tutorial/blob/master/.github/workflows/tests.yml)
re-runs all programs on Spark 4.3.0 and fails if any page is out of date.

```bash
python tools/sync_outputs.py            # after editing a program: refresh the pages
python tools/sync_outputs.py --check    # verify that all pages are up to date
```

---

## Books

<table>
  <tr>
    <td align="center" width="33%">
      <a href="https://www.oreilly.com/library/view/data-algorithms-with/9781492082378/">
        <img src="images/covers/data-algorithms-with-spark.jpg" alt="Data Algorithms with Spark" height="180"></a><br>
      <a href="https://github.com/mahmoudparsian/data-algorithms-with-spark/"><b>Data Algorithms with Spark</b></a><br>
      O'Reilly, 2022
    </td>
    <td align="center" width="33%">
      <a href="https://www.amazon.com/dp/B07X4B2218/ref=sr_1_2">
        <img src="images/covers/pyspark-algorithms.jpg" alt="PySpark Algorithms" height="180"></a><br>
      <a href="https://github.com/mahmoudparsian/pyspark-algorithms/"><b>PySpark Algorithms</b></a><br>
      Amazon, 2019
    </td>
    <td align="center" width="33%">
      <a href="http://shop.oreilly.com/product/0636920033950.do">
        <img src="images/covers/data-algorithms.jpg" alt="Data Algorithms" height="180"></a><br>
      <a href="https://github.com/mahmoudparsian/data-algorithms-book/"><b>Data Algorithms</b></a><br>
      O'Reilly, 2015
    </td>
  </tr>
</table>

---

## Further reading

* [Apache Spark: Python API (PySpark) documentation](https://spark.apache.org/docs/latest/api/python/index.html)
* [RDD Programming Guide](https://spark.apache.org/docs/latest/rdd-programming-guide.html)
* [Spark SQL, DataFrames and Datasets Guide](https://spark.apache.org/docs/latest/sql-programming-guide.html)
* [Getting started with PySpark - Part 1](http://www.mccarroll.net/blog/pyspark/)
* [Getting started with PySpark - Part 2](http://www.mccarroll.net/blog/pyspark2/index.html)
* [A really really fast introduction to PySpark](http://www.slideshare.net/hkarau/a-really-really-fast-introduction-to-py-spark-lightning-fast-cluster-computing-with-python-1)
* [PySpark](http://www.slideshare.net/thegiivee/pysaprk?qid=81cf1b31-8b19-4570-89a5-21d03cad6ecd&v=default&b=&from_search=9)
* [Basic Big Data Manipulation with PySpark](https://web.archive.org/web/20160325152510/http://bigdatasciencebootcamp.com/posts/Part_3/basic_big_data.html)
* [Working in Pyspark: Basics of Working with Data and RDDs](https://web.archive.org/web/2019/http://www.learnbymarketing.com/618/pyspark-rdd-basics-examples/)

---

## Questions/Comments

* [View Mahmoud Parsian's profile on LinkedIn](http://www.linkedin.com/in/mahmoudparsian)
* Please send me an email: mahmoud.parsian@yahoo.com
* [Twitter/X: @mahmoudparsian](http://twitter.com/mahmoudparsian)

Thank you!

````
best regards,
Mahmoud Parsian
````

## License

[Apache License 2.0](LICENSE.md)

[//]: # (metadata:)
[//]: # (Spark, PySpark, Python)
[//]: # (MapReduce, Distributed Algorithms, mappers, reducers, partitioners)
[//]: # (Transformations, Actions, RDDs, DataFrames, SQL)
