# PySpark DataFrame Class Sessions (Archive)

Interactive `pyspark` sessions recorded in class, 2018&ndash;2022, about
DataFrames and Spark SQL.

> **Archive notes.** `registerTempTable()` (removed in Spark 4) was
> replaced by `createOrReplaceTempView()`; outputs are from the original
> sessions. The employee and department files used here are in
> [`data/`](../../../data/README.md) (`emps_with_header.csv`, `emps_no_header.txt`,
> `depts.csv`, `name_dept_age_salary.csv`). For a tested, up-to-date
> program see [DataFrame basics](../../dataframes/README.md).

* [More DataFrame tutorials on the web](dataframe-examples.md)

| Date | Session | Recorded with | Topics |
|------|---------|---------------|--------|
| 2018-04-26 | [`dataframe-session-2018-04-26.txt`](dataframe-session-2018-04-26.txt) | Spark 2.2.1 | `select()`, `createOrReplaceTempView()`, `sql()`, `printSchema()` |
| 2018-05-15 | [`dataframe-session-2018-05-15.txt`](dataframe-session-2018-05-15.txt) | Spark 2.3.0 | `createDataFrame()`, `parallelize()`, `printSchema()`, `csv()`, `selectExpr()`, `createOrReplaceTempView()`, `sql()`, `fill()` |
| 2018-10-30 | [`dataframe-session-2018-10-30.txt`](dataframe-session-2018-10-30.txt) | Spark 2.3.0 / Python 2.7 | `printSchema()`, `createOrReplaceTempView()`, `sql()`, `selectExpr()`, `createDataFrame()` |
| 2019-02-14 | [`dataframe-session-2019-02-14.txt`](dataframe-session-2019-02-14.txt) | Spark 2.4.0 / Python 3.7 | `csv()`, `selectExpr()`, `printSchema()`, `createOrReplaceTempView()`, `sql()` |
| 2020-11-04 | [`dataframe-session-2020-11-04.txt`](dataframe-session-2020-11-04.txt) | Spark 3.0.0 / Python 3.7 | `csv()`, `printSchema()`, `selectExpr()`, `createOrReplaceTempView()`, `sql()`, `filter()` |
| 2021-05-12 | [`dataframe-session-2021-05-12-intro.txt`](dataframe-session-2021-05-12-intro.txt) | Spark 3.1.1 / Python 3.7 | `csv()`, `printSchema()`, `select()`, `distinct()`, `filter()`, `orderBy()`, `createOrReplaceTempView()`, `sql()` |
| 2022-05-12 | [`dataframe-session-2022-05-12.txt`](dataframe-session-2022-05-12.txt) | Spark 3.2.0 | `createDataFrame()`, `printSchema()`, `createOrReplaceTempView()`, `sql()` |
| 2022-05-19 | [`dataframe-session-2022-05-19-Converting-DataFrame-to-RDD.txt`](dataframe-session-2022-05-19-Converting-DataFrame-to-RDD.txt) | Spark 3.2.1 / Python 3.8 | `createDataFrame()`, `printSchema()`, `toDF()`, `parallelize()`, `map()` |
| &mdash; | [`VIDEO-DataFrames.txt`](VIDEO-DataFrames.txt) |  |  |
