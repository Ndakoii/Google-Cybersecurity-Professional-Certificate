"""Extract outdated device IDs and triage IP addresses from login logs."""

import re

# Find device IDs with the outdated "r15" prefix.
devices = (
    "r262c36 67bv8fy 41j1u2e r151dm4 1270t3o 42dr56i r15xk9h "
    "2j33krk 253be78 ac742a1 r15u9q5 zh86b2l ii286fq 9x482kt "
    "6oa6m6u x3463ac i4l56nq g07h55q 081qc9t r159r1u"
)
target_pattern = r"r15\w+"
outdated_devices = re.findall(target_pattern, devices)
print("Devices requiring OS updates:", outdated_devices)

# Sample login records include both IP addresses and malformed longer groups.
log_file = (
    "eraab 2022-05-10 6:03:41 192.168.152.148 \n"
    "iuduike 2022-05-09 6:46:40 192.168.22.115 \n"
    "smartell 2022-05-09 19:30:32 192.168.190.178 \n"
    "arutley 2022-05-12 17:00:59 1923.1689.3.24 \n"
    "rjensen 2022-05-11 0:59:26 192.168.213.128 \n"
    "aestrada 2022-05-09 19:28:12 1924.1680.27.57 \n"
    "asundara 2022-05-11 18:38:07 192.168.96.200 \n"
    "dkot 2022-05-12 10:52:00 1921.168.1283.75 \n"
    "abernard 2022-05-12 23:38:46 19245.168.2345.49 \n"
    "cjackson 2022-05-12 19:36:42 192.168.247.153 \n"
    "jclark 2022-05-10 10:48:02 192.168.174.117 \n"
    "alevitsk 2022-05-08 12:09:10 192.16874.1390.176 \n"
    "jrafael 2022-05-10 22:40:01 192.168.148.115 \n"
    "yappiah 2022-05-12 10:37:22 192.168.103.10654 \n"
    "daquino 2022-05-08 7:02:35 192.168.168.144"
)

# Require one-to-three digits per component and prevent partial matches
# within longer digit or dot sequences. Range validation is a separate step.
pattern = r"(?<![\d.])\d{1,3}(?:\.\d{1,3}){3}(?![\d.])"
valid_ip_addresses = re.findall(pattern, log_file)
flagged_addresses = [
    "192.168.190.178",
    "192.168.96.200",
    "192.168.174.117",
    "192.168.168.144",
]

# Compare extracted addresses against the watchlist for incident triage.
for address in valid_ip_addresses:
    if address in flagged_addresses:
        print("The IP address", address, "has been flagged for further analysis.")
    else:
        print("The IP address", address, "does not require further analysis.")
