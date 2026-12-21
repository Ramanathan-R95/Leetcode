# Write your MySQL query statement below
SELECT 
MAX(num) as num from
(SELECT num  FROM MyNumbers GROUP BY num
HAVING count(num) = 1) as UQ ;