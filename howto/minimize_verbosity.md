# How to Minimize the Verbosity of Spark

Spark logs a lot of `INFO` and `WARN` messages. There are three ways to
see fewer of them.

## 1. In the shell or in a program (easiest)

```python
spark.sparkContext.setLogLevel("ERROR")   # or "WARN"
```

## 2. For one `spark-submit` run

```bash
spark-submit --conf "spark.log.level=ERROR" my_program.py
```

## 3. For every run: edit `log4j2.properties`

Spark 3.3 and later use **Log4j 2**, so the file is `log4j2.properties`
(the old `log4j.properties` is ignored).

* Step 1: create the file from the template

  ```bash
  cp $SPARK_HOME/conf/log4j2.properties.template $SPARK_HOME/conf/log4j2.properties
  ```

* Step 2: in `$SPARK_HOME/conf/log4j2.properties`, change the root
  logger level from `info` to `warn` (or `error`):

  ```properties
  # Set everything to be logged to the console
  rootLogger.level = warn
  rootLogger.appenderRef.stdout.ref = console
  ```
