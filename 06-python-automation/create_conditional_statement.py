"""Create conditional statements for OS patching and login access control.

Course 7 — Automate Cybersecurity Tasks with Python (Module 2)
Implements automated OS update triage using if/elif/or and combined allow-list
plus organization-hours login validation using `in` and `and`.
"""

# Part 1: Automated Operating System Update Triage
system = "OS 3"

if system == "OS 2":
    print("no update needed")
elif system == "OS 1" or system == "OS 3":
    print("update needed")

# Part 2: Combined Allow-List & Organization-Hours Login Validation
approved_list = ["elarson", "bmoreno", "tshah", "sgilmore", "eraab"]
username = "bmoreno"
organization_hours = True

if username in approved_list and organization_hours == True:
    print("Login attempt made by an approved user during organization hours.")
else:
    print("Username not approved or login attempt made outside of organization hours.")
