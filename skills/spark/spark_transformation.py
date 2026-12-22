from pyspark.sql import SparkSession
if __name__ == "__main__":
    spark = SparkSession.builder.appName("Spark Transformation Example").getOrCreate()

    # Sample data
    data = [("Alice", 34), ("Bob", 45), ("Cathy", 29)]
    columns = ["Name", "Age"]

    # Create DataFrame
    df = spark.createDataFrame(data, columns)

    # Show original DataFrame
    print("Original DataFrame:")
    df.show()

    # Transformation: Filter rows where Age > 30
    filtered_df = df.filter(df.Age > 30)

    # Show transformed DataFrame
    print("Filtered DataFrame (Age > 30):")
    filtered_df.show()

    # Stop the Spark session
    spark.stop()