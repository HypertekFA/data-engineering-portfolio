from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.sql.types import StructType, StructField, StringType, IntegerType

spark = SparkSession.builder.appName("DataFrameExample").getOrCreate()

if __name__ == "__main__":
    simpleData = [("James", "Sales", "NY", 90000, 34, 10000), ("Michael", "Sales", "NY", 86000, 56, 20000),
                  ("Robert", "Sales", "CA", 81000, 30, 23000), ("Maria", "Finance", "CA", 90000, 24, 23000),
                  ("Raman", "Finance", "CA", 99000, 40, 24000), ("Scott", "Finance", "NY", 83000, 36, 19000),
                  ("Jen", "Finance", "NY", 79000, 53, 15000), ("Jeff", "Marketing", "CA", 80000, 25, 18000),
                  ("Kumar", "Marketing", "NY", 91000, 50, 21000)]
    columns = ["employee_name", "department", "state", "salary", "age", "bonus"]
    df = spark.createDataFrame(data=simpleData, schema=columns)
    df.printSchema()
    df.show(truncate=False)

    df.sort("department", "state" ).show(truncate=False)
    df.sort(col("department").desc(), col("state").asc()).show(truncate=False)

    df.orderBy("department", "state").show(truncate=False)

    df.createOrReplaceTempView("EMP")
    spark.sql("SELECT * FROM EMP ORDER BY department, state").show()

    schema = StructType([StructField("employee_name", StringType(), True),
                          StructField("department", StringType(), True),
                          StructField("state", StringType(), True),
                          StructField("salary", IntegerType(), True),
                          StructField("age", IntegerType(), True),
                          StructField("bonus", IntegerType(), True)])

    df = spark.createDataFrame(data=simpleData, schema=schema)
    df.show(truncate=False)

    df.groupBy("department").sum("salary").show(truncate=False)

    df.groupBy("department").avg("salary").show(truncate=False)


    df.groupBy("department").max("salary").show(truncate=False)

    df.groupBy("department").min("salary").show(truncate=False)

