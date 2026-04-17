from pyspark.sql import SparkSession
from pyspark.sql import functions as F
#from pyspark.sql.functions import split,explode
spark = SparkSession.builder \
    .appName("Practice Project - Read Text") \
    .getOrCreate()

df = spark.read.text("/dataset/vai.txt")
words_df = df.select(F.explode(F.split(df.value," ")).alias("word"))
words_df.show()
count_df = words_df.groupBy("word").agg(F.count().alias("countsof word"))
count_df.show()
#spark.stop()