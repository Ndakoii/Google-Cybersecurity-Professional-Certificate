-- ============================================================================
-- Portfolio Activity: SQL Joins for Incident Investigation & Asset Reconciliation
-- ============================================================================
-- Course:      Course 4 — Tools of the Trade: Linux and SQL
-- Database:    organization (MariaDB)
-- Tables:      machines, employees, log_in_attempts
-- Status:      Completed (Paired with sql-joins-investigation.md)
-- ============================================================================

-- Ensure target database is selected when executing in MariaDB:
-- USE organization;


-- ----------------------------------------------------------------------------
-- TASK 1: Asset-to-Owner Correlation (INNER JOIN on device_id)
-- Observed result: 185 matching rows.
-- Dot notation (table.column) resolves ambiguous device_id column names.
-- ----------------------------------------------------------------------------
SELECT *
FROM machines
INNER JOIN employees
    ON machines.device_id = employees.device_id;


-- ----------------------------------------------------------------------------
-- TASK 2A: Unassigned / Orphaned Devices Audit (LEFT JOIN on device_id)
-- Observed result: Last row returns NULL in username (unassigned asset).
-- ----------------------------------------------------------------------------
SELECT *
FROM machines
LEFT JOIN employees
    ON machines.device_id = employees.device_id;


-- ----------------------------------------------------------------------------
-- TASK 2B: Unprovisioned Employees Audit (RIGHT JOIN on device_id)
-- Observed result: Last row returns 'areyes' in username.
-- ----------------------------------------------------------------------------
SELECT *
FROM machines
RIGHT JOIN employees
    ON machines.device_id = employees.device_id;


-- ----------------------------------------------------------------------------
-- TASK 3: Employee Authentication Log Correlation (INNER JOIN on username)
-- Observed result: 200 rows linking employees to log_in_attempts.
-- ----------------------------------------------------------------------------
SELECT *
FROM employees
INNER JOIN log_in_attempts
    ON employees.username = log_in_attempts.username;


-- ----------------------------------------------------------------------------
-- PRODUCTION BEST PRACTICE: Explicit Column Selection (Avoid SELECT *)
-- Prevents duplicate join-key columns and reduces query overhead.
-- ----------------------------------------------------------------------------
SELECT
    m.device_id,
    m.operating_system,
    m.OS_patch_date,
    e.username,
    e.department,
    e.office
FROM machines AS m
LEFT JOIN employees AS e
    ON m.device_id = e.device_id;
