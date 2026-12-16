"""Create iterative loops for network triage and employee ID provisioning.

Course 7 — Automate Cybersecurity Tasks with Python (Module 2)
Demonstrates for/range(), while counters, IP allow-list auditing with break
termination, and bounded Sales employee ID generation (5000-5150, step 5).
"""

# Part 1A: Log failed network connection attempts using a for loop and range().
for _ in range(3):
    print("Connection could not be established.")

# Part 1B: Track failed network connection attempts using a while loop.
connection_attempts = 0
while connection_attempts < 3:
    print("Connection could not be established.")
    connection_attempts = connection_attempts + 1

# Part 2: Audit login IPs against an allow list and halt on unauthorized access.
allow_list = [
    "192.168.243.140",
    "192.168.205.12",
    "192.168.151.162",
    "192.168.178.71",
    "192.168.86.232",
    "192.168.3.24",
    "192.168.170.243",
    "192.168.119.173",
]
ip_addresses = [
    "192.168.142.245",
    "192.168.109.50",
    "192.168.86.232",
    "192.168.131.147",
    "192.168.205.12",
    "192.168.200.48",
]

for ip in ip_addresses:
    if ip in allow_list:
        print("IP address is allowed")
    else:
        print("IP address is not allowed. Further investigation of login activity required")
        break

# Part 3: Generate unique Sales employee IDs (5000 to 5150, divisible by 5).
employee_id = 5000
while employee_id <= 5150:
    print(employee_id)
    if employee_id == 5100:
        print("Only 10 valid employee ids remaining")
    employee_id = employee_id + 5
