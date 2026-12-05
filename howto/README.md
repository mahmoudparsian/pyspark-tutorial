# Basics of PySpark

* Spark is a multi-language engine for executing data engineering,
  data science, and machine learning on single-node machines or clusters.
* PySpark is the Python API for Spark.

If Spark is not installed yet, see
[Download, Install, and Run PySpark](download_install_run_spark.md).

## Start the PySpark shell

On a laptop you do **not** need to start a cluster: the shell runs Spark
in *local mode*, using all the cores of your machine.

```bash
$SPARK_HOME/bin/pyspark          # Spark downloaded from spark.apache.org
pyspark                          # or: installed with `pip install pyspark`
```

Successful execution gives you the PySpark prompt:

```text
Python 3.13.2 (v3.13.2:4f8bb3947cf, Feb  4 2025, 11:51:10) [Clang 15.0.0 (clang-1500.3.9.4)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
Welcome to
      ____              __
     / __/__  ___ _____/ /__
    _\ \/ _ \/ _ `/ __/  '_/
   /__ / .__/\_,_/_/ /_/\_\   version 4.3.0
      /_/

Using Python version 3.13.2 (v3.13.2:4f8bb3947cf, Feb  4 2025 11:51:10)
Spark context Web UI available at http://localhost:4040
Spark context available as 'sc' (master = local[*], app id = local-...).
SparkSession available as 'spark'.
>>>
```

The shell has already created two objects:

* `sc`, a `SparkContext`: use it to create **RDDs**.
* `spark`, a `SparkSession`: use it to create **DataFrames** and run SQL.

In a program (run with `spark-submit`) you create them yourself:

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("my-app").getOrCreate()
sc = spark.sparkContext
```

## Creating RDDs

You may create RDDs from:

* Python collections (lists, tuples, ...),
* text files on the local file system,
* S3, HDFS, and other storage systems,
* and other data sources.

### From a Python collection

Example 1:

```python
>>> data = [1, 2, 3, 4, 5, 8, 9]
>>> myRDD = sc.parallelize(data)
>>> myRDD.collect()
[1, 2, 3, 4, 5, 8, 9]
>>> myRDD.count()
7
```

Example 2: (key, value) pairs and `reduceByKey()`

```python
>>> kv = [('a',7), ('a', 2), ('b', 2), ('b',4), ('c',1), ('c',2), ('c',3), ('c',4)]
>>> rdd2 = sc.parallelize(kv)
>>> rdd2.collect()
[('a', 7), ('a', 2), ('b', 2), ('b', 4), ('c', 1), ('c', 2), ('c', 3), ('c', 4)]
>>> rdd3 = rdd2.reduceByKey(lambda x, y: x+y)
>>> sorted(rdd3.collect())
[('a', 9), ('b', 6), ('c', 10)]
```

(`sorted()` is only for display: the order of keys after a shuffle is not
guaranteed.)

Example 3: `groupByKey()`

```python
>>> rdd3 = rdd2.groupByKey()
>>> sorted(rdd3.collect())[:1]
[('a', <pyspark.resultiterable.ResultIterable object at 0x...>)]
>>> sorted(rdd3.mapValues(list).collect())
[('a', [7, 2]), ('b', [2, 4]), ('c', [1, 2, 3, 4])]
```

### From text files

`textFile()` creates an `RDD[String]` with one element per line:

```python
>>> rdd = sc.textFile("data/words.txt")                  # relative to the current directory
>>> rdd = sc.textFile("file:///dir1/dir2/myinputfile.txt") # local file system
>>> rdd = sc.textFile("hdfs://myhadoopserver:9000/dir1/dir2/myinputfile.txt")
>>> rdd = sc.textFile("s3a://my-bucket/dir1/")             # all files in a folder
```

The equivalent DataFrame readers are `spark.read.text()`,
`spark.read.csv()`, `spark.read.json()`, `spark.read.parquet()`, ...
(see [DataFrame basics](../tutorial/dataframes/README.md)).
