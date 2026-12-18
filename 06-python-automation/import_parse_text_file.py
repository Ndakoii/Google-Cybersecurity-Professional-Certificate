"""Read, append, and create security text files for the Course 7 lab."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
import_file = BASE_DIR / "login.txt"
allow_file = BASE_DIR / "allow_list.txt"
missing_entry = "jrafael,192.168.243.140,4:56:27,2022-05-09"
ip_addresses = (
    "192.168.218.160 192.168.97.225 192.168.145.158 192.168.108.13 "
    "192.168.60.153 192.168.96.200 192.168.247.153 192.168.3.252 "
    "192.168.116.187 192.168.15.110 192.168.39.246"
)

# Read the existing login log and split its whitespace-delimited records.
with open(import_file, "r", encoding="utf-8") as file:
    text = file.read()
login_records = text.split()
print(login_records)

# Append the missing entry only if it is not already present.
if missing_entry not in login_records:
    with open(import_file, "a", encoding="utf-8") as file:
        if text and not text.endswith(("\n", "\r")):
            file.write("\n")
        file.write(missing_entry)

# Create or replace the allow-list file with the authorized addresses.
with open(allow_file, "w", encoding="utf-8") as file:
    file.write(ip_addresses)

# Read back the allow list to verify the write.
with open(allow_file, "r", encoding="utf-8") as file:
    print(file.read())
