FROM apache/airflow:2.5.1
USER root
RUN apt-get update && apt-get install -y openjdk-17-jdk build-essential
USER airflow
RUN pip install --no-cache-dir psycopg2-binary pandas pymongo pyspark==3.4.1

