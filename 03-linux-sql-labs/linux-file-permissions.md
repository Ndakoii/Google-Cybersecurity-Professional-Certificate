# Linux File Permissions & User/Group Access Control

**Course:** Course 4 — *Tools of the Trade: Linux and SQL*  
**Focus Areas:** Linux CLI, Principle of Least Privilege, `chmod`, `chown`, User & Group Management  
**Status:** `Upcoming`  

---

## 1. Executive Summary

> **[Placeholder — Summarize the Linux permissions audit and hardening actions performed in the lab]**  
> This lab report documents an access control review and remediation exercise performed on a Linux system. Using standard Linux command-line utilities, overly permissive file and directory permissions were identified and corrected using `chmod` and `chown` to enforce the **Principle of Least Privilege (PoLP)** and prevent unauthorized read, write, or execution access.

---

## 2. Scenario & Scope

* **Target Environment:** `[e.g., Ubuntu / Debian Linux Workstation — /home/researcher2/projects]`
* **Security Objective:**
  * Inspect current ownership and permission bits across sensitive project files and directories.
  * Remove excessive permissions (such as world-writable `o+w` or unintended group access).
  * Ensure user/group ownership aligns with authorized organizational roles.

---

## 3. Methodology & Tools Used

* **Operating System:** Linux (Bash Shell)
* **Core Commands:**
  * `ls -la` — Inspect file types, permission strings (`rwxrwxrwx`), owner, and group
  * `chmod` — Modify read (`r=4`), write (`w=2`), and execute (`x=1`) permissions via symbolic or octal notation
  * `chown` — Update file owner and/or group ownership (`chown user:group target`)
  * `useradd` / `usermod` / `groupadd` — Manage user accounts and group memberships
  * `id` / `groups` — Verify active user UID/GID and supplementary group assignments

---

## 4. Findings & Analysis

### 4.1 Permissions Audit Table (Before vs. After)

| File / Directory Path | Initial Permissions & Owner | Security Risk Identified | Remediated Permissions & Owner | Command Executed |
| :--- | :--- | :--- | :--- | :--- |
| `[e.g., project_k.txt]` | `[e.g., -rw-rw-rw-]` | `[World-writable by any local user]` | `[e.g., -rw-r-----]` | `chmod o-w,g-w [file]` |
| `[e.g., project_m.txt]` | `[e.g., -rwxr-xr--]` | `[Unnecessary execute or group read bit]` | `[e.g., -rw-------]` | `chmod 600 [file]` |
| `[e.g., drafts/]` | `[e.g., drwxrwxrwx]` | `[Unauthorized directory modification risk]` | `[e.g., drwx------]` | `chmod 700 [dir]` |
| `[e.g., restricted_file.txt]` | `[e.g., researcher2:staff]` | `[Incorrect group ownership]` | `[e.g., researcher2:sec_team]` | `chown [user]:[group] [file]` |

### 4.2 Command Execution Log
> **[Placeholder — Paste verified terminal commands and `ls -la` outputs from the Coursera lab]**

```bash
# 1. Inspect initial directory state
ls -la

# 2. Apply least-privilege permissions
# chmod ...

# 3. Verify updated permissions and ownership
ls -la
```

---

## 5. Remediation & Recommendations

* **Enforce Least Privilege by Default:** Configure appropriate `umask` values (e.g., `027` or `077`) so newly created files do not default to world-readable or world-writable permissions.
* **Routine Access Audits:** Schedule periodic checks (`find /path -perm -0002`) to detect world-writable files or orphaned user/group ownership.
* **Group-Based Access Management:** Assign permissions to functional security groups rather than individual ad-hoc accounts to simplify onboarding and offboarding.
