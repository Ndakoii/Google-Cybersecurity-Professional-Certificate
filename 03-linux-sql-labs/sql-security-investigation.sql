-- ============================================================================
-- Portfolio Activity: Apply Filters to SQL Queries
-- ============================================================================
-- Course:      Course 4 — Tools of the Trade: Linux and SQL
-- Focus Areas: SQL Log Filtering (WHERE, AND, OR, NOT, LIKE),
--              Authentication Anomaly Detection & Endpoint Update Scoping
-- Status:      Completed (Paired with sql-security-investigation.md)
-- ============================================================================


-- ----------------------------------------------------------------------------
-- 1. Retrieve After Hours Failed Login Attempts
--    Combine time filter (> '18:00') and failed status (FALSE) with AND.
-- ----------------------------------------------------------------------------
SELECT *
FROM log_in_attempts
WHERE login_time > '18:00'
  AND success = FALSE;


-- ----------------------------------------------------------------------------
-- 2. Retrieve Login Attempts on Specific Dates
--    Use OR to isolate authentication events on two suspected incident dates.
-- ----------------------------------------------------------------------------
SELECT *
FROM log_in_attempts
WHERE login_date = '2022-05-09'
   OR login_date = '2022-05-08';


-- ----------------------------------------------------------------------------
-- 3. Retrieve Login Attempts Outside of Mexico
--    Combine NOT, LIKE, and '%' wildcard to exclude both 'MEX' and 'MEXICO'.
-- ----------------------------------------------------------------------------
SELECT *
FROM log_in_attempts
WHERE NOT country LIKE 'MEX%';


-- ----------------------------------------------------------------------------
-- 4. Retrieve Employees in Marketing (East Building)
--    Filter department and East office cluster simultaneously with AND + LIKE.
-- ----------------------------------------------------------------------------
SELECT *
FROM employees
WHERE department = 'Marketing'
  AND office LIKE 'East%';


-- ----------------------------------------------------------------------------
-- 5. Retrieve Employees in Finance or Sales
--    Use OR on the department column to scope two departments for patching.
-- ----------------------------------------------------------------------------
SELECT *
FROM employees
WHERE department = 'Finance'
   OR department = 'Sales';


-- ----------------------------------------------------------------------------
-- 6. Retrieve All Employees Not in IT
--    Use NOT to exclude Information Technology (already updated).
-- ----------------------------------------------------------------------------
SELECT *
FROM employees
WHERE NOT department = 'Information Technology';
