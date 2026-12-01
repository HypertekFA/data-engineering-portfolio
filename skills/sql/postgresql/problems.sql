
CREATE TABLE Department (
  id   INT PRIMARY KEY,
  name VARCHAR(255)
);

CREATE TABLE Employee (
  id           INT PRIMARY KEY,
  name         VARCHAR(255),
  salary       INT,
  departmentid INT,
  FOREIGN KEY (departmentid) REFERENCES Department(id)
);


INSERT INTO Department (id, name) VALUES
(1,  'Engineering'),
(2,  'Quality Assurance'),
(3,  'Human Resources'),
(4,  'Finance'),
(5,  'Marketing'),
(6,  'Sales'),
(7,  'Operations'),
(8,  'IT Support'),
(9,  'Legal'),
(10, 'Procurement');

INSERT INTO Employee (id, name, salary, departmentid) VALUES
(1,  'Faiz Amiree',   95000,  2),
(2,  'Sarah Johnson', 105000, 1),
(3,  'Michael Chen',  98000,  1),
(4,  'Priya Patel',   72000,  3),
(5,  'David Brown',   88000,  4),
(6,  'Emily Davis',   76000,  5),
(7,  'James Wilson',  81000,  6),
(8,  'Aisha Rahman',  90000,  7),
(9,  'Carlos Lopez',  69000,  8),
(10, 'Linda Moore',   110000, 9);


SELECT d.name   AS Department,
       e.name   AS Employee,
       e.salary AS Salary,
       rank() OVER (PARTITION BY e.departmentId ORDER BY e.salary DESC) AS SalaryRank
FROM Employee e
JOIN Department d ON e.departmentId = d.id
WHERE (e.departmentId, e.salary) IN (
  SELECT departmentId, MAX(salary)
  FROM Employee
  GROUP BY departmentId
  
);

WITH ranked AS (
  SELECT d.name AS Department, e.name AS Employee, e.salary AS Salary,
         RANK() OVER (PARTITION BY e.departmentId ORDER BY e.salary DESC) AS rnk
  FROM Employee e
  JOIN Department d ON e.departmentId = d.id
)
SELECT Department, Employee, Salary
FROM ranked
WHERE rnk = 1;


SELECT m.name
FROM Employee m
JOIN (
  SELECT managerId
  FROM Employee
  WHERE managerId IS NOT NULL
  GROUP BY managerId
) r ON m.id = r.managerId;
