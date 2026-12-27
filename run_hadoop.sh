#!/bin/bash
set -e
cd "$(dirname "$0")"
INPUT=${1:-/user/cloudera/retail/input}
OUTPUT=${2:-/user/cloudera/retail/output}
hadoop jar /usr/lib/hadoop-mapreduce/hadoop-streaming.jar \
  -D mapreduce.job.reduces=1 \
  -files mapper.py,reducer.py \
  -mapper 'python mapper.py' \
  -reducer 'python reducer.py' \
  -input "$INPUT" -output "$OUTPUT"
