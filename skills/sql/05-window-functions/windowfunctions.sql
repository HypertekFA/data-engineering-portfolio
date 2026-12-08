

SELECT customer_id, city, country, 
       RANK() OVER (PARTITION BY country ORDER BY city) AS city_rank
FROM customers
ORDER BY country, city;

Select customer_id, city, country, 
       DENSE_RANK() OVER (PARTITION BY country ORDER BY city) AS city_dense_rank
FROM customers
ORDER BY country, city;

select customer_id, city, country, 
       ROW_NUMBER() OVER (PARTITION BY country ORDER BY city) AS city_row_number
from customers
order by country, city;