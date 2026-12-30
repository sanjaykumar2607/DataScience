SELECT day, borough, issue, count(*), sum(timely), count(hours), round(sum(coalesce(hours,0)),4),
sum(seconds IS NULL),sum(CASE WHEN seconds<0 THEN 1 ELSE 0 END),
sum(CASE WHEN seconds BETWEEN 0 AND 86400 THEN 1 ELSE 0 END)
FROM tickets GROUP BY day,borough,issue ORDER BY day,borough,issue;
