# Linux File Permissions Audit & Least Privilege Remediation

**Course:** Course 4 — *Tools of the Trade: Linux and SQL*  
**Focus Areas:** Linux Bash CLI, File & Directory Permissions (`chmod`, `ls -la`), Principle of Least Privilege (PoLP)  
**Language:** English (Primary) | Vietnamese Translation Below  
**Status:** `Completed`  

---

## 1. Project Overview

This lab documents a hands-on Linux filesystem **Security Audit** conducted on `/home/researcher2/projects`, a shared project workspace owned by `researcher2` and associated with the `research_team` group. During the audit, overly permissive access controls were identified across project documents, a hidden archive file, and a private working directory. Applying the **Principle of Least Privilege (PoLP)**, each object's permission bits were remediated using `chmod` to eliminate unauthorized read, write, and directory-traversal access while preserving legitimate operational workflows.

* **Target Directory:** `/home/researcher2/projects`
* **Owner / Group Context:** `researcher2` / `research_team`
* **Security Objective:** Enforce Least Privilege across files, hidden dotfiles, and directories to prevent unauthorized access, tampering, and insider exposure.

---

## 2. Audit Findings & Remediation Table

| Target Object | Before (`ls -la`) | Identified Vulnerability | Remediation Command | After (`ls -la`) |
| :--- | :--- | :--- | :--- | :--- |
| `project_k.txt` | `-rw-rw-rw-` | The `other` (world) permission class has write (`w`) access, allowing any local system user to modify or overwrite the file. | `chmod o-w project_k.txt` | `-rw-rw-r--` |
| `project_m.txt` | `-rw-r-----` | Restricted file where the `research_team` group still holds read (`r`) permission; only the owner (`researcher2`) should access it. | `chmod g-r project_m.txt` | `-rw-------` |
| `.project_x.txt` *(hidden archive)* | `-rw-rw----` / `-rw-------` | Read-only archive file still retained write (`w`) permissions (risking accidental or unauthorized tampering) and lacked consistent read-only (`r`) access for owner and group. | `chmod u=r,g=r,o= .project_x.txt` | `-r--r-----` |
| `drafts/` *(directory)* | `drwx--x---` | The `research_team` group retains execute (`x`) permission, permitting group members to traverse (`cd`) into a private directory. | `chmod g-x drafts` | `drwx------` |

---

## 3. Command Execution Log

```bash
# 1. Navigate to the target project workspace
cd /home/researcher2/projects

# 2. Audit all files and directories, including hidden dotfiles (-a) in long format (-l)
ls -la

# 3. Remove world-writable permission from project_k.txt
chmod o-w project_k.txt

# 4. Revoke group read permission on restricted file project_m.txt
chmod g-r project_m.txt

# 5. Enforce strict read-only archive permissions for owner & group on hidden .project_x.txt
chmod u=r,g=r,o= .project_x.txt

# 6. Revoke group execute/traversal permission on private directory drafts/
chmod g-x drafts

# 7. Verify all remediated permissions match Least Privilege baselines
ls -la
```

---

## 4. Key Takeaways

1. **File vs. Directory Permission Semantics (`r`, `w`, `x`):**
   * **For Files:** `r` (read) allows viewing file contents; `w` (write) allows modifying or truncating contents; `x` (execute) allows running the file as a program or script.
   * **For Directories:** `r` allows listing directory entries (`ls`); `w` allows creating, deleting, or renaming files inside the directory; `x` allows traversing (`cd`) into the directory and accessing known file paths inside it. Removing `g-x` on `drafts/` therefore blocks `research_team` from entering the private folder.
2. **Importance of `ls -la` for Hidden Artifacts:**
   * Standard `ls -l` omits dotfiles starting with `.` (such as `.project_x.txt`). Always passing `-a` (`ls -la`) ensures hidden configuration files, archives, and potentially unauthorized scripts are never overlooked during a security audit.
3. **Reducing the Internal Attack Surface via PoLP:**
   * Enforcing the **Principle of Least Privilege** ensures users and groups receive only the minimum permissions required for their roles—directly mitigating **insider threats**, accidental data corruption, and **privilege escalation** or lateral movement if a local account is compromised.

---

## 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)

### 1. Tổng quan dự án (Project Overview)

Bài lab này ghi lại quy trình **Kiểm toán bảo mật (Security Audit)** đối với phân quyền hệ thống tệp trên Linux tại thư mục `/home/researcher2/projects`, thuộc quyền sở hữu của tài khoản `researcher2` và nhóm `research_team`. Quá trình kiểm tra đã phát hiện nhiều tệp dự án, một tệp lưu trữ ẩn và một thư mục riêng tư đang được cấp quyền quá mức cần thiết. Bằng cách áp dụng **Nguyên tắc Đặc quyền tối thiểu (Principle of Least Privilege — PoLP)** và công cụ `chmod`, toàn bộ quyền truy cập dư thừa đã được thu hồi nhằm ngăn chặn hành vi đọc, chỉnh sửa hoặc truy cập trái phép trong khi vẫn duy trì hoạt động công việc hợp lệ.

* **Thư mục mục tiêu:** `/home/researcher2/projects`
* **Chủ sở hữu / Nhóm:** `researcher2` / `research_team`
* **Mục tiêu bảo mật:** Thực thi nguyên tắc Đặc quyền tối thiểu đối với tệp thường, tệp ẩn và thư mục để giảm thiểu rủi ro rò rỉ hoặc sửa đổi dữ liệu trái phép.

---

### 2. Bảng phát hiện lỗ hổng & Khắc phục (Audit Findings & Remediation Table)

| Đối tượng | Trước (`ls -la`) | Lỗ hổng phát hiện | Lệnh khắc phục | Sau (`ls -la`) |
| :--- | :--- | :--- | :--- | :--- |
| `project_k.txt` | `-rw-rw-rw-` | Nhóm `other` (mọi người dùng trên hệ thống) có quyền ghi (`w`), cho phép chỉnh sửa hoặc ghi đè tệp trái phép. | `chmod o-w project_k.txt` | `-rw-rw-r--` |
| `project_m.txt` | `-rw-r-----` | Tệp hạn chế nhưng nhóm `research_team` vẫn còn quyền đọc (`r`); chỉ chủ sở hữu (`researcher2`) được phép truy cập. | `chmod g-r project_m.txt` | `-rw-------` |
| `.project_x.txt` *(tệp ẩn lưu trữ)* | `-rw-rw----` / `-rw-------` | Tệp lưu trữ chỉ đọc nhưng vẫn còn quyền ghi (`w`) (dễ bị sửa đổi ngoài ý muốn) hoặc thiếu quyền đọc nhất quán cho nhóm. | `chmod u=r,g=r,o= .project_x.txt` | `-r--r-----` |
| `drafts/` *(thư mục)* | `drwx--x---` | Nhóm `research_team` vẫn có quyền thực thi (`x`), cho phép thành viên trong nhóm đi vào (`cd`) thư mục riêng tư. | `chmod g-x drafts` | `drwx------` |

---

### 3. Nhật ký câu lệnh thực thi (Command Execution Log)

```bash
# 1. Di chuyển vào thư mục dự án cần kiểm toán
cd /home/researcher2/projects

# 2. Kiểm tra chi tiết quyền của toàn bộ tệp và thư mục, bao gồm cả tệp ẩn (-a)
ls -la

# 3. Thu hồi quyền ghi của nhóm other trên project_k.txt
chmod o-w project_k.txt

# 4. Thu hồi quyền đọc của nhóm research_team trên tệp hạn chế project_m.txt
chmod g-r project_m.txt

# 5. Thiết lập chế độ chỉ đọc (read-only) cho chủ sở hữu và nhóm trên tệp ẩn .project_x.txt
chmod u=r,g=r,o= .project_x.txt

# 6. Thu hồi quyền thực thi/truy cập (x) của nhóm trên thư mục riêng tư drafts/
chmod g-x drafts

# 7. Kiểm tra lại toàn bộ quyền sau khi khắc phục để xác nhận đạt chuẩn PoLP
ls -la
```

---

### 4. Bài học bảo mật rút ra (Key Takeaways)

1. **Sự khác biệt ý nghĩa của `r`, `w`, `x` đối với Tệp và Thư mục:**
   * **Đối với Tệp (File):** `r` cho phép đọc nội dung; `w` cho phép chỉnh sửa/ghi đè; `x` cho phép chạy tệp như chương trình hoặc script.
   * **Đối với Thư mục (Directory):** `r` cho phép liệt kê danh sách tệp bên trong (`ls`); `w` cho phép tạo, xóa hoặc đổi tên tệp trong thư mục; `x` cho phép truy cập đi vào thư mục (`cd`) và truy xuất các tệp bên trong. Do đó, việc chạy `chmod g-x drafts` giúp chặn hoàn toàn khả năng thành viên nhóm truy cập vào thư mục riêng tư.
2. **Tầm quan trọng của `ls -la` khi kiểm tra tệp ẩn:**
   * Lệnh `ls -l` thông thường sẽ bỏ qua các tệp ẩn bắt đầu bằng dấu chấm `.` (như `.project_x.txt`). Luôn sử dụng cờ `-a` (`ls -la`) trong quy trình kiểm toán để đảm bảo không bỏ sót tệp cấu hình, tệp lưu trữ ẩn hoặc tệp độc hại ẩn giấu.
3. **Cách PoLP thu hẹp bề mặt tấn công nội bộ (*Insider Threat / Privilege Escalation*):**
   * Áp dụng **Nguyên tắc Đặc quyền tối thiểu (PoLP)** đảm bảo mỗi người dùng và nhóm chỉ có đúng quyền cần thiết cho công việc, qua đó hạn chế rủi ro đe dọa nội gián, sai sót thao tác dữ liệu và ngăn chặn leo thang đặc quyền nếu một tài khoản nội bộ bị chiếm đoạt.
