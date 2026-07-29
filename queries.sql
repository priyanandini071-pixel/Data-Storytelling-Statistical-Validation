-- ==========================================================
-- Data Storytelling & Statistical Validation
-- SQL Analysis Queries
-- ==========================================================


-- 1. View Complete Dataset
-- Purpose: Understand the raw data

SELECT *
FROM dataset;


-- ==========================================================
-- 2. Dataset Size
-- Purpose: Find number of records

SELECT COUNT(*) AS total_records
FROM dataset;


-- ==========================================================
-- 3. Check Available Columns
-- Purpose: Understand dataset structure

DESCRIBE dataset;


-- ==========================================================
-- 4. Check Missing Values
-- Purpose: Identify incomplete records

SELECT
    COUNT(*) AS total_records,
    SUM(CASE WHEN column_name IS NULL THEN 1 ELSE 0 END) AS missing_values
FROM dataset;


-- ==========================================================
-- 5. Remove Duplicate Records
-- Purpose: Data cleaning

SELECT *,
COUNT(*) AS duplicate_count
FROM dataset
GROUP BY column1, column2
HAVING COUNT(*) > 1;


-- ==========================================================
-- 6. Basic Statistical Summary

SELECT
    COUNT(*) AS total_records,
    AVG(value_column) AS average_value,
    MIN(value_column) AS minimum_value,
    MAX(value_column) AS maximum_value
FROM dataset;


-- ==========================================================
-- 7. Category Wise Analysis
-- Purpose: Identify high-performing categories

SELECT
    category,
    COUNT(*) AS total_count,
    AVG(value_column) AS average_value,
    SUM(value_column) AS total_value
FROM dataset
GROUP BY category
ORDER BY total_value DESC;


-- ==========================================================
-- 8. Top Performing Categories

SELECT
    category,
    SUM(value_column) AS total_value
FROM dataset
GROUP BY category
ORDER BY total_value DESC
LIMIT 10;


-- ==========================================================
-- 9. Date Based Trend Analysis
-- Purpose: Analyze growth patterns

SELECT
    YEAR(date_column) AS year,
    MONTH(date_column) AS month,
    SUM(value_column) AS monthly_value
FROM dataset
GROUP BY YEAR(date_column),
         MONTH(date_column)
ORDER BY year, month;


-- ==========================================================
-- 10. Daily Performance Analysis

SELECT
    date_column,
    SUM(value_column) AS daily_value
FROM dataset
GROUP BY date_column
ORDER BY date_column;


-- ==========================================================
-- 11. Customer/Group Analysis

SELECT
    customer_column,
    COUNT(*) AS total_transactions,
    SUM(value_column) AS total_value
FROM dataset
GROUP BY customer_column
ORDER BY total_value DESC;


-- ==========================================================
-- 12. Find Maximum Value Records

SELECT *
FROM dataset
WHERE value_column =
(
    SELECT MAX(value_column)
    FROM dataset
);


-- ==========================================================
-- 13. Find Minimum Value Records

SELECT *
FROM dataset
WHERE value_column =
(
    SELECT MIN(value_column)
    FROM dataset
);


-- ==========================================================
-- 14. Correlation Preparation Query
-- Used for relationship analysis

SELECT
    column1,
    column2
FROM dataset
WHERE column1 IS NOT NULL
AND column2 IS NOT NULL;


-- ==========================================================
-- 15. Frequency Distribution

SELECT
    category,
    COUNT(*) AS frequency
FROM dataset
GROUP BY category
ORDER BY frequency DESC;


-- ==========================================================
-- 16. Percentage Contribution Analysis

SELECT
    category,
    SUM(value_column) AS category_value,
    ROUND(
        SUM(value_column) * 100 /
        (SELECT SUM(value_column) FROM dataset),
        2
    ) AS percentage_contribution
FROM dataset
GROUP BY category;


-- ==========================================================
-- 17. Hypothesis Testing Data Extraction
-- Compare two groups

SELECT
    category,
    value_column
FROM dataset
WHERE category IN ('Group_A','Group_B');


-- ==========================================================
-- 18. Outlier Detection

SELECT *
FROM dataset
WHERE value_column >
(
    SELECT AVG(value_column) +
    3 * STDDEV(value_column)
    FROM dataset
);


-- ==========================================================
-- 19. Final Clean Dataset Export

SELECT *
FROM dataset
INTO OUTFILE 'cleaned_data.csv'
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n';


-- ==========================================================
-- END OF SQL ANALYSIS
-- ==========================================================