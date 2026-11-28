-- ============================================================================
-- SQL Security & Login Investigation Queries
-- ============================================================================
-- Course:      Course 4 — Tools of the Trade: Linux and SQL
-- Focus Areas: Log Filtering, Anomaly Detection, Asset & Patch Inventory Audits
-- Status:      Upcoming (Template Ready for Lab Data)
-- ============================================================================
--
-- 1. EXECUTIVE SUMMARY
--    This SQL investigation script provides standardized queries to detect
--    suspicious authentication activity (failed logins, after-hours access,
--    foreign/unauthorized IP addresses) and audit corporate machine inventories
--    and patch compliance across organizational departments.
--
-- 2. SCENARIO & SCOPE
--    - Tables (adjust names to match lab schema):
--        * log_in_attempts (event_id, username, login_date, login_time,
--                           country, ip_address, success)
--        * employees       (employee_id, device_id, username, department, office)
--        * machines        (device_id, operating_system, OS_patch_date,
--                           employee_id)
--
-- 3. METHODOLOGY & TOOLS USED
--    - Standard SQL (SQLite / PostgreSQL / BigQuery compatible)
--    - Clauses & Operators: SELECT, FROM, WHERE, AND, OR, NOT, LIKE,
--                           BETWEEN, INNER JOIN, LEFT JOIN, ORDER BY
-- ============================================================================


-- ----------------------------------------------------------------------------
-- QUERY 1: Retrieve Failed Login Attempts After Business Hours
-- Purpose: Identify potential brute-force or unauthorized off-hours access.
-- ----------------------------------------------------------------------------
SELECT
    event_id,
    username,
    login_date,
    login_time,
    country,
    ip_address,
    success
FROM log_in_attempts
WHERE success = 0
  AND login_time > '18:00:00'
ORDER BY login_date DESC, login_time DESC;


-- ----------------------------------------------------------------------------
-- QUERY 2: Investigate Logins on Specific Incident Dates
-- Purpose: Isolate all login events surrounding a suspected breach window.
-- ----------------------------------------------------------------------------
SELECT
    event_id,
    username,
    login_date,
    login_time,
    country,
    ip_address,
    success
FROM log_in_attempts
WHERE login_date BETWEEN '2022-05-08' AND '2022-05-09'
ORDER BY login_date ASC, login_time ASC;


-- ----------------------------------------------------------------------------
-- QUERY 3: Detect Logins Outside Authorized Geographic Regions
-- Purpose: Filter out expected domestic traffic (e.g., MEX / USA) using LIKE/NOT.
-- ----------------------------------------------------------------------------
SELECT
    event_id,
    username,
    login_date,
    login_time,
    country,
    ip_address,
    success
FROM log_in_attempts
WHERE NOT (country LIKE 'MEX%' OR country LIKE 'USA%')
ORDER BY login_date DESC;


-- ----------------------------------------------------------------------------
-- QUERY 4: Audit Departmental Machines Requiring Security Updates (JOIN)
-- Purpose: Correlate employees and devices to identify unpatched systems.
-- ----------------------------------------------------------------------------
SELECT
    e.employee_id,
    e.username,
    e.department,
    e.office,
    m.device_id,
    m.operating_system,
    m.OS_patch_date
FROM employees AS e
INNER JOIN machines AS m
    ON e.device_id = m.device_id
WHERE m.operating_system LIKE 'OS 1%'
   OR m.OS_patch_date < '2022-01-01'
ORDER BY e.department ASC, m.OS_patch_date ASC;


-- ----------------------------------------------------------------------------
-- QUERY 5: Identify Employees Without Assigned Managed Devices (LEFT JOIN)
-- Purpose: Detect asset inventory discrepancies or shadow IT endpoints.
-- ----------------------------------------------------------------------------
SELECT
    e.employee_id,
    e.username,
    e.department,
    m.device_id
FROM employees AS e
LEFT JOIN machines AS m
    ON e.device_id = m.device_id
WHERE m.device_id IS NULL;


-- ============================================================================
-- 4. FINDINGS & ANALYSIS (Placeholder)
--    - Total suspicious failed logins identified: [Insert Count]
--    - Key anomalous IP(s) / Country(ies):         [Insert IPs / Countries]
--    - Unpatched devices requiring remediation:    [Insert Device IDs]
--
-- 5. REMEDIATION & RECOMMENDATIONS
--    - Enforce account lockout thresholds and MFA on external authentication.
--    - Apply conditional access / geo-blocking policies for unexpected regions.
--    - Prioritize patching on outdated OS endpoints identified in Query 4.
-- ============================================================================
