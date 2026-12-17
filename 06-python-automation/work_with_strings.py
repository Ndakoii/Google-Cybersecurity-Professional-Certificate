"""Standardize employee IDs and inspect device IDs and URLs with strings."""

# Convert the numeric ID to text, then add a prefix if it is shorter than five characters.
employee_id = 4186
employee_id = str(employee_id)
if len(employee_id) < 5:
    employee_id = "E" + employee_id
print(employee_id)

# Index and slice the device ID to extract a character and its three-character prefix.
device_id = "r262c36"
print(device_id[3])
print(device_id[0:3])

# Use the extension's index to locate the domain boundary in the plain URL string.
url = "https://exampleURL1.com"
print(url[0:8])
ind = url.index(".com")
print(url[ind:ind + 4])
print(url[8:ind])
