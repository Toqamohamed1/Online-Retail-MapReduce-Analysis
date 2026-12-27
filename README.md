# Online Retail Revenue Analysis by Country
Python Hadoop Streaming implementation for Cloudera QuickStart 5.13.

- mapper.py: filters invalid transactions and emits country/revenue pairs.
- reducer.py: sums revenue for each country from sorted mapper output.
- run_hadoop.sh: reconstructed job submission script (not a Java Driver class).

## Run
Place the original Online Retail II CSV in this directory. Upload it to HDFS if not already uploaded:

```bash
hdfs dfs -mkdir -p /user/cloudera/retail/input
hdfs dfs -put online_retail_II.csv /user/cloudera/retail/input/
head -n 10 online_retail_II.csv | python mapper.py | sort | python reducer.py
bash run_hadoop.sh /user/cloudera/retail/input /user/cloudera/retail/output_new
hdfs dfs -cat /user/cloudera/retail/output_new/part-00000 | sort -t $'\t' -k2,2nr | head -n 10
```
Use a new output directory for each run. Dataset is not bundled.
