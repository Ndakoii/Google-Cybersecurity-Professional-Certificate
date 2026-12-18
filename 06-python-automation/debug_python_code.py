"""Demonstrate corrected code for seven common Python debugging tasks."""

from pathlib import Path
from tempfile import TemporaryDirectory


# Task 1: The for-loop header ends with a colon.
print("Task 1: Loop header")
usernames_list = ["elarson", "bmoreno", "sgilmore"]
for username in usernames_list:
    print(username)


# Task 2: Strings are closed and list items are comma-separated.
print("\nTask 2: Corrected username list")
usernames_list = ["elarson", "bmoreno", "sgilmore"]
print(usernames_list)


# Task 3: The print call has balanced parentheses.
print("\nTask 3: Corrected print call")
print("update needed".upper())


# Task 4: Use equality comparison, correct indentation, and consistent spelling.
print("\nTask 4: Corrected conditional")
usernames_list = ["elarson", "bmoreno", "sgilmore"]
username = "bmoreno"
if username == "bmoreno":
    print("Approved user:", username)
    if username in usernames_list:
        print("Username found in the approved list.")


# Task 5: A five-item list has valid indexes from 0 through 4.
print("\nTask 5: Valid list index")
usernames_list = ["elarson", "bmoreno", "sgilmore", "eraab", "gesparza"]
print(usernames_list[4])


# Task 6: The with header uses a colon, and split() is called on the string.
print("\nTask 6: Corrected file parsing")
with TemporaryDirectory() as temporary_directory:
    import_file = Path(temporary_directory) / "allow_list.txt"
    import_file.write_text("192.168.1.10 192.168.1.11", encoding="utf-8")

    with open(import_file, "r", encoding="utf-8") as file:
        ip_addresses = file.read()

    ip_addresses = ip_addresses.split()
    print(ip_addresses)


# Task 7: Map each operating system to its matching schedule index.
print("\nTask 7: Corrected patch-schedule indexes")
patch_schedule = ["OS 1: update needed", "OS 2: no update needed"]
os_1_instruction = patch_schedule[0]
os_2_instruction = patch_schedule[1]
print(os_1_instruction)
print(os_2_instruction)
