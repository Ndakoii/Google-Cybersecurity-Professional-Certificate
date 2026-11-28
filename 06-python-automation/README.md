# Automated IP Allow List Updater (`update_allow_list.py`)

**Course:** Course 7 — *Automate Cybersecurity Tasks with Python*  
**Focus Areas:** Python File I/O, List & String Parsing, Access Control Automation  
**Status:** `Upcoming`  

---

## 1. Executive Summary

> **[Placeholder — Summarize the business need and automation outcome]**  
> Manually maintaining network access control lists is error-prone and introduces security risk when revoked IP addresses remain active too long. [`update_allow_list.py`](./update_allow_list.py) automates the maintenance of `allow_list.txt` by reading authorized IP entries, filtering out decommissioned or unauthorized addresses from a `remove_list`, and writing the updated allow list back to disk.

---

## 2. Scenario & Scope

* **Operational Context:** An organization restricts access to sensitive internal resources using an IP allow list (`allow_list.txt`). Periodically, employees leave, change roles, or retire devices, requiring specific IP addresses to be removed promptly.
* **Automation Input:**
  * `import_file` (`allow_list.txt`): Whitespace-separated list of currently permitted IPv4 addresses.
  * `remove_list`: Python list of revoked IP addresses slated for removal.
* **Automation Output:** Updated `allow_list.txt` containing only currently authorized IP addresses.

---

## 3. Methodology & Tools Used

* **Language:** Python 3 (`pathlib`, context managers `with open(...)`, list comprehensions, `set` lookups)
* **Core Security Principle:** Timely access revocation and reduction of human error in repetitive security operations.

---

## 4. Findings & Algorithm Analysis

### 4.1 Step-by-Step Algorithm Walkthrough
1. **Open & Read (`with file_path.open("r")`)**: Safely opens `allow_list.txt` using a context manager so the file handle is automatically closed even if an error occurs.
2. **Parse String to List (`.read().split()`)**: Converts the raw file text into a Python list of individual IP strings, normalizing spaces or newline delimiters.
3. **Revoke Unauthorized Entries**: Converts `remove_list` into a `set` for $O(1)$ average membership lookup, then builds `updated_ips` preserving the original ordering of valid IPs while avoiding in-place list mutation bugs during iteration.
4. **Persist Updated List (`with file_path.open("w")`)**: Joins the remaining authorized IPs and overwrites `allow_list.txt` cleanly.

### 4.2 Lab Test Results (Placeholder)

| Metric | Value |
| :--- | :--- |
| **Initial IPs in `allow_list.txt`** | `[Insert Count]` |
| **IPs Requested for Removal** | `[Insert Count]` |
| **Remaining Authorized IPs** | `[Insert Count]` |
| **Verification Status** | `[Passed / Pending Lab Data]` |

---

## 5. Remediation & Security Considerations

* **Input Validation:** In production environments, validate IPv4/IPv6 syntax using Python's built-in `ipaddress` module before modifying firewall or ACL configs.
* **Atomic Writes & Backups:** Create a timestamped backup of `allow_list.txt` before overwriting, and log every removed IP address to an audit trail for accountability.
* **Least Privilege Execution:** Restrict write permissions on both `update_allow_list.py` and `allow_list.txt` (`chmod 640` / `750`) so unauthorized users cannot tamper with permitted IPs.

### Usage
```bash
python update_allow_list.py
```
