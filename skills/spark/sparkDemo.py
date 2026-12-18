
from pyspark.sql import SparkSession
if __name__ == "__main__":
    spark:SparkSession = SparkSession.builder.master("local[1]").appName("bootcamp.com").getOrCreate()

    rddInput = spark.sparkContext.textFile("/Users/digitaledge/Documents/data-engineering/data-engineering-portfolio/skills/spark/test.txt")
    rddIndia = rddInput.filter(lambda line: "India" in line.split())

    print(rddIndia.count())

    rddOutPut = (rddIndia.flatMap(lambda line: line.split(" ")).map(lambda word: (word, 1))
                 .reduceByKey(lambda a, b: a + b)).map(lambda x : (x[1], x[0])).sortByKey(ascending=True)

    print(rddOutPut.collect())
    spark.stop()


