
from pyspark.context import SparkContext
from awsglue.context import GlueContext

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

input_path = "s3://health-insurance-input/"
output_path = "s3://health-insurance-clean/"

df = spark.read.csv(input_path, header=True)

# Basic cleaning
df = df.dropna()

df.write.mode("overwrite").csv(output_path, header=True)
