from pyspark.sql import functions as F
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType


def transform(df: DataFrame) -> DataFrame:
    return (
        df.withColumnRenamed("carr", "car")
        .withColumn("AvgWeight", F.lit(200))
        .withColumn("kilowatt_power", F.col("horsepower") * 100)
    )


if __name__ == "__main__":
    spark = SparkSession.builder.appName("Spark Assessment").getOrCreate()
    try:
        data = [
            ("Ford Torino", 140, 3449, "US"),
            ("Chevrolet Monte Carlo", 150, 3761, "US"),
            ("BMW 2002", 113, 2234, "Europe"),
        ]
        schema = StructType([
            StructField("car", StringType(), False),
            StructField("horsepower", IntegerType(), False),
            StructField("weight", IntegerType(), False),
            StructField("origin", StringType(), False),
        ])
        df = spark.createDataFrame(data, schema)
        transform(df).show()
    finally:
        spark.stop()
