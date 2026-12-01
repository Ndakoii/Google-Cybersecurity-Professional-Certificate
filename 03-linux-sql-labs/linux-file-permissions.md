# Portfolio Activity: Manage Authorization & File Permissions in Linux

**Course:** Course 4 — *Tools of the Trade: Linux and SQL*  
**Activity:** *Use Linux Commands to Manage File Permissions*  
**Focus Areas:** Linux Bash CLI (`ls -la`, `chmod`), 10-Character Permission Strings, Principle of Least Privilege (PoLP)  
**Language:** English (Primary) | Vietnamese Translation Below  
**Status:** `Completed`  

---

## 1. Project Description

As a cybersecurity analyst supporting the `research_team` group, I conducted a filesystem authorization and permissions audit inside the `/home/researcher2/projects` directory. The objective of this engagement was to identify misconfigured or overly permissive file and directory permissions and apply Linux command-line tools (`ls -la` and `chmod`) to revoke unauthorized access. Enforcing the **Principle of Least Privilege (PoLP)** ensures that sensitive research files, hidden archives, and private working directories remain accessible only to authorized users.

---

## 2. Check File and Directory Details

To inspect all objects inside `/home/researcher2/projects`, the `ls -la` command is used:
* **`-l` (long listing format):** Displays detailed metadata for each entry, including the 10-character permission string, link count, owner (`researcher2`), owning group (`research_team`), file size, modification timestamp, and filename.
* **`-a` (all entries):** Reveals hidden files and directories whose names begin with a dot (`.`), such as `.project_x.txt`, which standard `ls` and `ls -l` omit.

### Initial Directory Listing (`ls -la`)

```bash
researcher2@linux:~$ cd /home/researcher2/projects
researcher2@linux:~/projects$ ls -la
total 32
drwxr-xr-x 3 researcher2 research_team 4096 May 10 10:00 .
drwxr-xr-x 5 researcher2 research_team 4096 May 10 09:50 ..
drwx--x--- 2 researcher2 research_team 4096 May 10 10:00 drafts
-rw-rw-rw- 1 researcher2 research_team  128 May 10 10:00 project_k.txt
-rw-r----- 1 researcher2 research_team  256 May 10 10:00 project_m.txt
-rw-rw-r-- 1 researcher2 research_team  512 May 10 10:00 project_r.txt
-rw-rw-r-- 1 researcher2 research_team  384 May 10 10:00 project_t.txt
-rw-rw---- 1 researcher2 research_team  192 May 10 10:00 .project_x.txt
```

### Initial Permissions Summary

| Object | Type | Initial 10-Character Permission String | Owner : Group | Initial Assessment |
| :--- | :--- | :--- | :--- | :--- |
| `drafts` | Directory | `drwx--x---` | `researcher2:research_team` | Non-compliant — group holds execute/traversal (`x`) access |
| `project_k.txt` | Regular File | `-rw-rw-rw-` | `researcher2:research_team` | Non-compliant — `other` holds write (`w`) access |
| `project_m.txt` | Regular File | `-rw-r-----` | `researcher2:research_team` | Non-compliant — restricted file grants `group` read (`r`) access |
| `project_r.txt` | Regular File | `-rw-rw-r--` | `researcher2:research_team` | Compliant — standard read/write for user/group, read-only for other |
| `project_t.txt` | Regular File | `-rw-rw-r--` | `researcher2:research_team` | Compliant — standard read/write for user/group, read-only for other |
| `.project_x.txt` | Hidden Archive File | `-rw-rw----` | `researcher2:research_team` | Non-compliant — archive retains write (`w`) bits instead of read-only |

---

## 3. Describe the Permissions String

Every Linux permission string consists of **10 characters** divided into four logical segments. Using **`drwx--x---`** (directory `drafts`) and **`-rw-rw-rw-`** (file `project_k.txt`) from the initial audit output:

```text
Example 1 (drafts/):        d | rwx | --x | ---
Example 2 (project_k.txt):  - | rw- | rw- | rw-
                            │    │     │     │
                            │    │     │     └── Characters 8–10: Other (all other local users)
                            │    │     └──────── Characters 5–7:  Group (research_team)
                            │    └────────────── Characters 2–4:  User / Owner (researcher2)
                            └─────────────────── Character 1:     Object Type (d = directory, - = file)
```

* **Character 1 (File Type):** Identifies whether the entry is a directory (`d`) or a regular file (`-`).
* **Characters 2–4 (`user` / owner):** Permissions granted to the file owner (`researcher2`):
  * `r` (**Read**): View file contents or list directory entries.
  * `w` (**Write**): Modify file contents or create/delete/rename entries in a directory.
  * `x` (**Execute**): Run a file as a program/script, or traverse (`cd`) into a directory.
  * In `drafts/` (`rwx`), `researcher2` has full read, write, and directory-entry permissions.
* **Characters 5–7 (`group`):** Permissions granted to members of the owning group (`research_team`). In `drafts/` (`--x`), group members cannot list or modify files directly (`--`), but holding `x` allows them to enter the private directory.
* **Characters 8–10 (`other`):** Permissions granted to all other local users on the system. In `project_k.txt` (`rw-`), any user outside `research_team` can both read and overwrite the file, violating data integrity.

---

## 4. Remediation Steps & Command Execution

### 4.1 Change File Permissions (`project_k.txt` & `project_m.txt`)
* **`project_k.txt`:** Revoked write (`w`) access from `other` (`chmod o-w project_k.txt`), updating permissions from `-rw-rw-rw-` to `-rw-rw-r--` so unauthorized users cannot alter the file.
* **`project_m.txt`:** Revoked read (`r`) access from `group` (`chmod g-r project_m.txt`), updating permissions from `-rw-r-----` to `-rw-------` so only the owner (`researcher2`) can read or modify this restricted document.

### 4.2 Change File Permissions on a Hidden File (`.project_x.txt`)
* **`.project_x.txt`:** Applied explicit read-only archive permissions (`chmod u=r,g=r,o= .project_x.txt`), transitioning `-rw-rw----` to `-r--r-----`. Both `researcher2` and `research_team` retain read access (`r--`), all write permissions are removed to protect archive integrity, and `other` is denied all access.

### 4.3 Change Directory Permissions (`drafts/`)
* **`drafts/`:** Revoked execute/traversal (`x`) permission from `group` (`chmod g-x drafts`), updating `drwx--x---` to `drwx------` so only `researcher2` can enter or access the private drafts directory.

### 4.4 Before vs. After Remediation Comparison

| Object | Before (`ls -la`) | Remediation Command | After (`ls -la`) | Compliance Outcome |
| :--- | :--- | :--- | :--- | :--- |
| `project_k.txt` | `-rw-rw-rw-` | `chmod o-w project_k.txt` | `-rw-rw-r--` | World-writable risk eliminated |
| `project_m.txt` | `-rw-r-----` | `chmod g-r project_m.txt` | `-rw-------` | Restricted strictly to owner |
| `.project_x.txt` | `-rw-rw----` | `chmod u=r,g=r,o= .project_x.txt` | `-r--r-----` | Hidden archive locked as read-only |
| `drafts/` | `drwx--x---` | `chmod g-x drafts` | `drwx------` | Private directory isolated to owner |
| `project_r.txt` | `-rw-rw-r--` | *No change required* | `-rw-rw-r--` | Already compliant |
| `project_t.txt` | `-rw-rw-r--` | *No change required* | `-rw-rw-r--` | Already compliant |

### 4.5 Command Execution Log & Post-Remediation Verification

```bash
researcher2@linux:~/projects$ chmod o-w project_k.txt
researcher2@linux:~/projects$ chmod g-r project_m.txt
researcher2@linux:~/projects$ chmod u=r,g=r,o= .project_x.txt
researcher2@linux:~/projects$ chmod g-x drafts
researcher2@linux:~/projects$ ls -la
total 32
drwxr-xr-x 3 researcher2 research_team 4096 May 10 10:05 .
drwxr-xr-x 5 researcher2 research_team 4096 May 10 09:50 ..
drwx------ 2 researcher2 research_team 4096 May 10 10:05 drafts
-rw-rw-r-- 1 researcher2 research_team  128 May 10 10:05 project_k.txt
-rw------- 1 researcher2 research_team  256 May 10 10:05 project_m.txt
-rw-rw-r-- 1 researcher2 research_team  512 May 10 10:05 project_r.txt
-rw-rw-r-- 1 researcher2 research_team  384 May 10 10:05 project_t.txt
-r--r----- 1 researcher2 research_team  192 May 10 10:05 .project_x.txt
```

---

## 5. Summary

Through systematic auditing with `ls -la` and targeted permission hardening with `chmod`, all over-privileged access paths in `/home/researcher2/projects` were successfully remediated: public write access was stripped from `project_k.txt`, group read access was removed from restricted file `project_m.txt`, the hidden archive `.project_x.txt` was locked down as read-only (`-r--r-----`), and group traversal into the private `drafts/` directory was blocked (`drwx------`). Collectively, these changes align the workspace with the **Principle of Least Privilege**, directly safeguarding both the **Confidentiality** of sensitive research files and the **Integrity** of archived and collaborative project data against accidental modification or insider misuse.

---

## 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)

### 1. Mô tả dự án (Project Description)

Với vai trò là chuyên viên phân tích an ninh mạng hỗ trợ nhóm nghiên cứu (`research_team`), tôi đã tiến hành rà soát và kiểm toán quyền truy cập hệ thống tệp trong thư mục `/home/researcher2/projects`. Mục tiêu của dự án là phát hiện các cấu hình phân quyền sai lệch hoặc cấp quyền quá mức, đồng thời sử dụng các câu lệnh Linux (`ls -la`, `chmod`) để thu hồi quyền truy cập trái phép. Việc thực thi **Nguyên tắc Đặc quyền tối thiểu (Principle of Least Privilege — PoLP)** đảm bảo các tài liệu nghiên cứu nhạy cảm, tệp lưu trữ ẩn và thư mục làm việc riêng tư chỉ có thể được truy cập bởi đúng đối tượng được ủy quyền.

---

### 2. Kiểm tra chi tiết tệp và thư mục (Check File and Directory Details)

Để kiểm tra toàn bộ đối tượng bên trong `/home/researcher2/projects`, lệnh `ls -la` được sử dụng:
* **`-l` (long listing format):** Hiển thị thông tin chi tiết gồm chuỗi 10 ký tự phân quyền, số liên kết, chủ sở hữu (`researcher2`), nhóm sở hữu (`research_team`), kích thước tệp, thời gian chỉnh sửa và tên tệp.
* **`-a` (all entries):** Hiển thị tất cả tệp và thư mục, bao gồm cả các tệp ẩn bắt đầu bằng dấu chấm `.` (như `.project_x.txt`) mà lệnh `ls` hoặc `ls -l` thông thường sẽ ẩn đi.

#### Danh sách phân quyền ban đầu (`ls -la`)

```bash
researcher2@linux:~$ cd /home/researcher2/projects
researcher2@linux:~/projects$ ls -la
total 32
drwxr-xr-x 3 researcher2 research_team 4096 May 10 10:00 .
drwxr-xr-x 5 researcher2 research_team 4096 May 10 09:50 ..
drwx--x--- 2 researcher2 research_team 4096 May 10 10:00 drafts
-rw-rw-rw- 1 researcher2 research_team  128 May 10 10:00 project_k.txt
-rw-r----- 1 researcher2 research_team  256 May 10 10:00 project_m.txt
-rw-rw-r-- 1 researcher2 research_team  512 May 10 10:00 project_r.txt
-rw-rw-r-- 1 researcher2 research_team  384 May 10 10:00 project_t.txt
-rw-rw---- 1 researcher2 research_team  192 May 10 10:00 .project_x.txt
```

#### Tổng hợp trạng thái phân quyền ban đầu

| Đối tượng | Loại | Chuỗi 10 ký tự ban đầu | Chủ sở hữu : Nhóm | Đánh giá ban đầu |
| :--- | :--- | :--- | :--- | :--- |
| `drafts` | Thư mục | `drwx--x---` | `researcher2:research_team` | Chưa đạt — nhóm còn quyền thực thi/truy cập (`x`) |
| `project_k.txt` | Tệp thường | `-rw-rw-rw-` | `researcher2:research_team` | Chưa đạt — nhóm `other` có quyền ghi (`w`) |
| `project_m.txt` | Tệp thường | `-rw-r-----` | `researcher2:research_team` | Chưa đạt — tệp hạn chế nhưng nhóm vẫn còn quyền đọc (`r`) |
| `project_r.txt` | Tệp thường | `-rw-rw-r--` | `researcher2:research_team` | Đạt chuẩn — chủ sở hữu/nhóm đọc & ghi, `other` chỉ đọc |
| `project_t.txt` | Tệp thường | `-rw-rw-r--` | `researcher2:research_team` | Đạt chuẩn — chủ sở hữu/nhóm đọc & ghi, `other` chỉ đọc |
| `.project_x.txt` | Tệp ẩn lưu trữ | `-rw-rw----` | `researcher2:research_team` | Chưa đạt — tệp lưu trữ vẫn còn quyền ghi (`w`) thay vì chỉ đọc |

---

### 3. Giải mã chuỗi 10 ký tự phân quyền (Describe the Permissions String)

Mỗi chuỗi phân quyền trong Linux gồm **10 ký tự**, chia thành 4 phần rõ rệt. Lấy hai ví dụ thực tế từ kết quả kiểm tra là **`drwx--x---`** (thư mục `drafts`) và **`-rw-rw-rw-`** (tệp `project_k.txt`):

```text
Ví dụ 1 (drafts/):        d | rwx | --x | ---
Ví dụ 2 (project_k.txt):  - | rw- | rw- | rw-
                          │    │     │     │
                          │    │     │     └── Ký tự 8–10: Other (tất cả người dùng khác trên hệ thống)
                          │    │     └──────── Ký tự 5–7:  Group (nhóm sở hữu research_team)
                          │    └────────────── Ký tự 2–4:  User (chủ sở hữu tệp researcher2)
                          └─────────────────── Ký tự 1:    Loại đối tượng (d = thư mục, - = tệp thông thường)
```

* **Ký tự 1 (Loại đối tượng):** Xác định đối tượng là thư mục (`d` = directory) hay tệp thông thường (`-` = regular file).
* **Ký tự 2–4 (`user` — chủ sở hữu tệp):** Quyền dành riêng cho chủ sở hữu (`researcher2`), gồm:
  * `r` (**Read — Đọc**): Xem nội dung tệp hoặc liệt kê danh sách trong thư mục.
  * `w` (**Write — Ghi/Sửa**): Chỉnh sửa nội dung tệp hoặc tạo/xóa/đổi tên mục bên trong thư mục.
  * `x` (**Execute — Thực thi**): Chạy tệp như chương trình/script, hoặc đi vào (`cd`) thư mục.
* **Ký tự 5–7 (`group` — nhóm sở hữu `research_team`):** Quyền áp dụng cho các thành viên thuộc nhóm `research_team`. Với `drafts/` (`--x`), dù nhóm không thể xem danh sách (`-`) hay ghi (`-`), quyền `x` vẫn cho phép thành viên đi vào thư mục riêng tư này.
* **Ký tự 8–10 (`other` — người dùng khác):** Quyền áp dụng cho mọi tài khoản khác trên hệ thống. Với `project_k.txt` (`rw-`), bất kỳ người dùng nào ngoài nhóm cũng có thể đọc và ghi đè nội dung tệp, đe dọa trực tiếp tính toàn vẹn dữ liệu.

---

### 4. Các bước khắc phục & Giải thích câu lệnh (Remediation Steps & Command Execution)

#### 4.1 Thay đổi quyền truy cập tệp thường (`project_k.txt` & `project_m.txt`)
* **`project_k.txt`:** Chạy `chmod o-w project_k.txt` để thu hồi quyền ghi (`w`) của nhóm `other`, chuyển phân quyền từ `-rw-rw-rw-` thành `-rw-rw-r--`.
* **`project_m.txt`:** Chạy `chmod g-r project_m.txt` để thu hồi quyền đọc (`r`) của nhóm `research_team` trên tệp hạn chế, chuyển từ `-rw-r-----` thành `-rw-------` (chỉ chủ sở hữu `researcher2` được phép đọc và sửa).

#### 4.2 Thay đổi quyền trên tệp ẩn lưu trữ (`.project_x.txt`)
* **`.project_x.txt`:** Chạy `chmod u=r,g=r,o= .project_x.txt` để thiết lập chế độ **chỉ đọc (`r`)** cho `user` và `group`, đồng thời xóa toàn bộ quyền của `other`, chuyển từ `-rw-rw----` thành `-r--r-----` nhằm bảo vệ tệp lưu trữ khỏi bị chỉnh sửa.

#### 4.3 Thay đổi quyền trên thư mục (`drafts/`)
* **`drafts/`:** Chạy `chmod g-x drafts` để thu hồi quyền thực thi/truy cập (`x`) của nhóm `research_team`, chuyển từ `drwx--x---` thành `drwx------` để chỉ duy nhất `researcher2` được phép truy cập vào thư mục nháp riêng tư.

#### 4.4 Bảng so sánh Trước / Sau khi khắc phục

| Đối tượng | Trước (`ls -la`) | Lệnh khắc phục | Sau (`ls -la`) | Kết quả bảo mật |
| :--- | :--- | :--- | :--- | :--- |
| `project_k.txt` | `-rw-rw-rw-` | `chmod o-w project_k.txt` | `-rw-rw-r--` | Loại bỏ quyền ghi công khai của `other` |
| `project_m.txt` | `-rw-r-----` | `chmod g-r project_m.txt` | `-rw-------` | Giới hạn quyền đọc/ghi chỉ cho chủ sở hữu |
| `.project_x.txt` | `-rw-rw----` | `chmod u=r,g=r,o= .project_x.txt` | `-r--r-----` | Khóa tệp ẩn lưu trữ ở chế độ chỉ đọc |
| `drafts/` | `drwx--x---` | `chmod g-x drafts` | `drwx------` | Cô lập thư mục riêng tư chỉ cho `researcher2` |
| `project_r.txt` | `-rw-rw-r--` | *Không cần thay đổi* | `-rw-rw-r--` | Đã đạt chuẩn PoLP |
| `project_t.txt` | `-rw-rw-r--` | *Không cần thay đổi* | `-rw-rw-r--` | Đã đạt chuẩn PoLP |

#### 4.5 Nhật ký thực thi lệnh & Kiểm chứng sau khắc phục

```bash
researcher2@linux:~/projects$ chmod o-w project_k.txt
researcher2@linux:~/projects$ chmod g-r project_m.txt
researcher2@linux:~/projects$ chmod u=r,g=r,o= .project_x.txt
researcher2@linux:~/projects$ chmod g-x drafts
researcher2@linux:~/projects$ ls -la
total 32
drwxr-xr-x 3 researcher2 research_team 4096 May 10 10:05 .
drwxr-xr-x 5 researcher2 research_team 4096 May 10 09:50 ..
drwx------ 2 researcher2 research_team 4096 May 10 10:05 drafts
-rw-rw-r-- 1 researcher2 research_team  128 May 10 10:05 project_k.txt
-rw------- 1 researcher2 research_team  256 May 10 10:05 project_m.txt
-rw-rw-r-- 1 researcher2 research_team  512 May 10 10:05 project_r.txt
-rw-rw-r-- 1 researcher2 research_team  384 May 10 10:05 project_t.txt
-r--r----- 1 researcher2 research_team  192 May 10 10:05 .project_x.txt
```

---

### 5. Tóm tắt kết quả (Summary)

Thông qua quá trình kiểm toán bằng `ls -la` và điều chỉnh phân quyền bằng `chmod`, toàn bộ lỗ hổng cấp quyền quá mức trong `/home/researcher2/projects` đã được khắc phục triệt để: loại bỏ quyền ghi công khai trên `project_k.txt`, thu hồi quyền đọc nhóm trên tệp hạn chế `project_m.txt`, khóa tệp lưu trữ ẩn `.project_x.txt` ở trạng thái chỉ đọc (`-r--r-----`) và cô lập hoàn toàn quyền truy cập vào thư mục riêng tư `drafts/` (`drwx------`). Các thay đổi này đưa hệ thống tệp tuân thủ chặt chẽ **Nguyên tắc Đặc quyền tối thiểu (PoLP)**, trực tiếp bảo vệ **tính Bảo mật (Confidentiality)** và **tính Toàn vẹn (Integrity)** cho dữ liệu nghiên cứu của nhóm `research_team`.
