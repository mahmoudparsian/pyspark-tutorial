#!/bin/bash
# Run word_count.py with spark-submit.
#
# define Spark's installed directory (or use `pip install pyspark`,
# which puts spark-submit on your PATH)
# export SPARK_HOME="$HOME/spark-4.3.0"
SPARK_SUBMIT="${SPARK_HOME:+$SPARK_HOME/bin/}spark-submit"
#
# this script's directory and the repository's data directory
HERE="$(cd "$(dirname "$0")" && pwd)"
INPUT_PATH="${1:-$HERE/../../data/words.txt}"
#
# define your PySpark program
PROG="$HERE/word_count.py"
#
# submit your spark application
"$SPARK_SUBMIT" "$PROG" "$INPUT_PATH"
