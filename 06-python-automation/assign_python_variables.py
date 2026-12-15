"""Assign Python variables and inspect data types for security automation.

Course 7 — Automate Cybersecurity Tasks with Python (Module 1)
Demonstrates variable assignment/reassignment, core data types (str, list, int,
bool) via type(), and login attempt threshold validation using `<=`.
"""

# Track device identifier and inspect its string type.
device_id = "72e08x0"
device_id_type = type(device_id)
print("device_id:", device_id)
print("device_id type:", device_id_type)

# Create and update the approved user allow list.
username_list = ["madebowa", "jnguyen", "tbecker", "nhersh", "redwards"]
print("Initial username_list:", username_list)
print("username_list type:", type(username_list))

username_list = ["madebowa", "jnguyen", "tbecker", "nhersh", "redwards", "lpope"]
print("Updated username_list:", username_list)

# Track login limits and current login attempts.
max_logins = 3
login_attempts = 2
print("max_logins type:", type(max_logins))
print("login_attempts type:", type(login_attempts))

# Evaluate threshold within limit (2 <= 3 -> True) and exceeding limit (4 <= 3 -> False).
print("login_attempts (2) <= max_logins (3):", login_attempts <= max_logins)
login_attempts = 4
print("login_attempts (4) <= max_logins (3):", login_attempts <= max_logins)

# Track binary authentication status as a Boolean.
login_status = False
login_status_type = type(login_status)
print("login_status:", login_status)
print("login_status type:", login_status_type)
