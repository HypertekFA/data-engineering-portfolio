from pyspark.shell import spark
from pyspark.sql import SparkSession
from pyspark.sql import SparkSession
if __name__ == "__main__":
    simpleData = [("James", "Sales", "NY", 90000, 34, 10000), ("Michael", "Sales", "NY", 86000, 56, 20000),
                  ("Robert", "Sales", "CA", 81000, 30, 23000), ("Maria", "Finance", "CA", 90000, 24, 23000)]
    columns = ["employee_name", "department", "state", "salary", "age", "bonus"]
    df = spark.createDataFrame(data=simpleData, schema=columns)
    df.show()
    df.groupBy("department").sum("salary").show()

    simpleData2 = [("James", "Sales", "NY", 90000, 34, 10000), ("Maria", "Finance", "CA", 90000, 24, 23000),
                   ("Jen", "Finance", "NY", 79000, 53, 15000), ("Jeff", "Marketing", "CA", 80000, 25, 18000),
                   ("Kumar", "Marketing", "NY", 91000, 50, 21000)]
    columns2 = ["employee_name", "department", "state", "salary", "age", "bonus"]
    df2 = spark.createDataFrame(data=simpleData2, schema=columns2)

    union = df.unionByName(df2)

    union.show()

    disDF = df.unionByName(df2).distinct()
    disDF.show()

    rdd = disDF.rdd.map(lambda row: row["employee_name"]).collect()
    for employee in rdd:
        print(employee)





