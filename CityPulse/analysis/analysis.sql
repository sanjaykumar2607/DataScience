-- One row per request. The seven-day test uses local wall clock time, inclusive.
CREATE TABLE tickets AS
WITH timed AS (
 SELECT id, date(opened) AS day, borough, issue, status,
        unixepoch(closed)-unixepoch(opened) AS seconds
 FROM raw
)
SELECT *, CASE WHEN seconds BETWEEN 0 AND 604800 THEN 1 ELSE 0 END AS timely,
 CASE WHEN seconds >= 0 THEN seconds / 3600.0 END AS hours
FROM timed;
CREATE VIEW performance AS
WITH groups AS (
 SELECT borough, issue, count(*) AS requests, sum(timely) AS within7,
 count(*)-sum(timely) AS missed, count(hours) AS dated,
 round(avg(hours),2) AS avg_hours, sum(seconds<0) AS reversed_dates
 FROM tickets GROUP BY borough,issue
)
SELECT *,round(100.0*within7/requests,2) AS rate,
 dense_rank() OVER(PARTITION BY borough ORDER BY missed DESC) AS priority
FROM groups;
CREATE VIEW daily AS
SELECT day,borough,issue,count(*) AS requests,sum(timely) AS within7,
 count(hours) AS dated,round(sum(coalesce(hours,0)),4) AS total_hours
FROM tickets GROUP BY day,borough,issue;
