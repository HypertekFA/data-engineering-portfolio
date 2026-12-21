from pyspark.sql import SparkSession
if __name__ == "__main__":
    spark = SparkSession.builder.master("local[*]").appName("ECommerce").getOrCreate()

    data = [
        "1,101,5001,Laptop,Electronics,1000.0,1",
        "2,102,5002,Headphones,Electronics,50.0,2",
        "3,101,5003,Book,Books,20.0,3",
        "4,103,5004,Laptop,Electronics,1000.0,1",
        "5,102,5005,Chair,Furniture,150.0,1"
    ]

    rdd = spark.sparkContext.parallelize(data)

    transaction_tuples_rdd = rdd.map(lambda line: tuple(line.split(",")))

    high_quantity_transactions_rdd = transaction_tuples_rdd.filter(lambda x: int(x[6]) > 1)

    product_flat_rdd = transaction_tuples_rdd.flatMap(lambda x: [x[3]])
    pair_rdd = transaction_tuples_rdd.map(lambda x: (x [1], x[3], float(x[5]) * int(x[6])))

    customer_spending_rdd = pair_rdd.map(lambda x: (x[0], x[2])).reduceByKey(lambda a, b: a + b)

    customer_products_rdd = transaction_tuples_rdd.map(lambda x: (x[1], x[3])).groupByKey().mapValues(list)

    product_category_data = [
        ('Laptop', 'Electronics'),
        ('Headphones', 'Electronics'),
        ('Book', 'Books'),
        ('Chair', 'Furniture')
    ]

    product_category_rdd = spark.sparkContext.parallelize(product_category_data)

    customer_product_category_rdd = pair_rdd.map(lambda x: (x[0], x[1])).join(product_category_rdd).map(lambda x: (x[1][0], x[1][1]))

    total_spending = customer_spending_rdd.collect()
    print("Total spending per customer:")
    for customer, spending in total_spending:
        print(f"Customer {customer}: ${spending}")

    # save the result in a single text file

    customer_spending_rdd.coalesce(1).saveAsTextFile("output/customer_spending")

    order_list = [
        (1, 101, 5001, 'Laptop', 'Electronics', 1000.0, 1),
        (2, 102, 5002, 'Headphones', 'Electronics',50.0, 2),
        (3, 101, 5003, 'Book', 'Books', 20.0, 3),
        (4, 103, 5004, 'Laptop', 'Electronics', 1000.0, 1),
        (5, 102, 5005, 'Chair', 'Furniture', 150.0, 1)
    ]

    order_list = spark.sparkContext.parallelize(order_list)

    tuple_list = order_list.map(lambda x: (x[1], x[3], float(x[5]) * int(x[6]))).collect()
    print("Customer spending and products:")
    for customer, product, spending in tuple_list:
        print(f"Customer {customer} bought {product} and spent ${spending}")







