from pyspark.sql import SparkSession
from pyspark.sql.types import IntegerType, StructType, StructField, StringType
import re


spark = SparkSession.builder.getOrCreate()


rdd= spark.sparkContext.textFile("/dataset/vai1.txt")
print(rdd.collect())


cleaned_rdd = rdd.map(lambda line: re.sub(r'[^a-zA-Z0-9, ]', '', line))
split_rdd  = cleaned_rdd.map(lambda line:line.split(","))
print(split_rdd.collect())

convert_rdd = split_rdd.map(lambda x:(int(x[0]), x[1], x[2]))

schema= StructType([
         StructField("id", IntegerType(), True),
         StructField("name", StringType(), True),
         StructField("city", StringType(), True)
])


df =spark.createDataFrame(convert_rdd,schema)
df.show()