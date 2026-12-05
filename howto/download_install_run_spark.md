# Download, Install, and Run PySpark

## 1. Requirements

| Software | Version for Spark 4.3.0 | Check with |
|----------|-------------------------|------------|
| Java (JDK) | **17, 21, or 25** | `java -version` |
| Python | **3.11 or later** | `python3 --version` |

On macOS, Linux, or Windows (WSL is recommended on Windows).

## 2. Install

### Option A: with `pip` (easiest, for a laptop)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install pyspark==4.3.0
pyspark --version
```

This installs Spark itself and puts `pyspark` and `spark-submit` on your
`PATH`.

### Option B: download the Spark distribution

Download `spark-4.3.0-bin-hadoop3.tgz` from
<https://spark.apache.org/downloads.html> and unpack it:

```bash
cd $HOME
tar zxf spark-4.3.0-bin-hadoop3.tgz
export SPARK_HOME=$HOME/spark-4.3.0-bin-hadoop3
export PATH=$SPARK_HOME/bin:$PATH
```

Add the two `export` lines to your `~/.zshrc` or `~/.bashrc` to keep them.

## 3. Run the PySpark shell

```bash
pyspark
```

```python
>>> data = ["john", "paul", "george", "ringo"]
>>> rdd = sc.parallelize(data)
>>> rdd.collect()
['john', 'paul', 'george', 'ringo']
>>> rdd.map(lambda x: x.upper()).collect()
['JOHN', 'PAUL', 'GEORGE', 'RINGO']
```

See [Basics of PySpark](README.md) for more.

## 4. Run a PySpark program

```bash
git clone https://github.com/mahmoudparsian/pyspark-tutorial.git
cd pyspark-tutorial
spark-submit tutorial/wordcount/word_count.py data/words.txt
```

## 5. Use your own Python functions

Functions defined in your program or shell are shipped to the executors
automatically:

```python
>>> def fun2(s):
...     return s + " zaza"
...
>>> rdd.map(fun2).collect()
['john zaza', 'paul zaza', 'george zaza', 'ringo zaza']
```

Functions in a separate module (`my_module.py`) must be shipped too:
use `spark-submit --py-files my_module.py ...` or, in code,
`sc.addPyFile("my_module.py")` before `import my_module`
(see the [DNA base counting](../tutorial/dna-basecount/README.md) example).

An external program can process RDD elements with `pipe()`; each element
is written to the program's standard input as one line:

```bash
$ cat hello.py
#!/usr/bin/env python3
import sys
for line in sys.stdin:
    print("hello " + line.strip())
$ chmod +x hello.py
```

```python
>>> rdd.pipe("./hello.py").collect()
['hello john', 'hello paul', 'hello george', 'hello ringo']
```

## 6. (Optional) A standalone cluster

On a laptop you do not need a cluster: `pyspark` and `spark-submit` use
local mode (`--master local[*]`). To try Spark's standalone cluster
manager (Option B only):

```bash
$SPARK_HOME/sbin/start-master.sh
$SPARK_HOME/sbin/start-worker.sh spark://$(hostname):7077
jps                                  # shows Master and Worker
open http://localhost:8080           # the master's web UI
pyspark --master spark://$(hostname):7077
$SPARK_HOME/sbin/stop-all.sh         # when done
```

To quiet Spark's log messages, see [How to Minimize the Verbosity of Spark](minimize_verbosity.md).
