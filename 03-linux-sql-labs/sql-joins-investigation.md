# SQL Joins for Incident Investigation & Asset Reconciliation

**Course:** Course 4 — *Tools of the Trade: Linux and SQL*  
**Activity:** *Complete a SQL Join*  
**Database Engine:** MariaDB (`organization` database)  
**Focus Areas:** Relational Joins (`INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`), Asset Reconciliation, Incident Forensics  
**Language:** English (Primary) | Vietnamese Translation Below  
**Status:** `Completed`  

---

## 1. Project Overview

During a cybersecurity incident investigation involving multiple compromised workstations across the organization, essential forensic and asset-management records were fragmented across three relational tables—`machines`, `employees`, and `log_in_attempts`—within the MariaDB `organization` database. Because no single table contained the complete picture linking hardware devices, assigned personnel, and authentication events, relational SQL joins (`INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`) were executed across common join keys (`device_id` and `username`). This investigation reconciles endpoint ownership, uncovers unassigned/orphaned assets and unprovisioned employees, and correlates internal user profiles with historical login activity.

* **Database & Tables:** `organization` (`machines`, `employees`, `log_in_attempts`)
* **Join Keys:** `device_id` (`machines` ↔ `employees`), `username` (`employees` ↔ `log_in_attempts`)
* **Companion Script:** [`sql-joins-investigation.sql`](./sql-joins-investigation.sql)

---

## 2. SQL Join Execution & Security Analysis

### Task 1 — Asset-to-Owner Correlation (`INNER JOIN` on `device_id`)

```sql
SELECT *
FROM machines
INNER JOIN employees
    ON machines.device_id = employees.device_id;
```

* **Observed Result:** Returned **185 matching records** correlating rows across `machines` and `employees`.
* **Security Analysis:**
  * `INNER JOIN` retains **only** records where `device_id` exists in both tables, producing a verified inventory of active workstations currently mapped to accountable employees. During malware containment, this allows incident responders to immediately identify which employee owns a compromised host and isolate the right user account and endpoint.
  * **Why Dot Notation (`table.column`) Is Required:** Both `machines` and `employees` contain a `device_id` column. Specifying `machines.device_id = employees.device_id` prevents SQL ambiguity errors (`Column 'device_id' in on clause is ambiguous`) by explicitly qualifying which table each key belongs to.

---

### Task 2 — Unassigned Assets & Unprovisioned Users Audit (`LEFT JOIN` vs. `RIGHT JOIN`)

#### Query 1 (`LEFT JOIN` — Hardware-First Asset Audit)

```sql
SELECT *
FROM machines
LEFT JOIN employees
    ON machines.device_id = employees.device_id;
```

* **Observed Result:** The final row returned **`NULL`** in the `username` column (and associated `employees` columns).
* **Security Analysis:**
  * `LEFT JOIN` preserves **all rows from the left table (`machines`)**, appending matching `employees` records where available and filling unmatched employee fields with `NULL`.
  * Any row displaying `NULL` in `username` reveals a physical or virtual machine registered in `machines` that has **no assigned employee owner**—a critical indicator of **Shadow IT, orphaned assets, or unreturned decommissioned hardware** that may remain unpatched or unmonitored.

#### Query 2 (`RIGHT JOIN` — Personnel-First Provisioning Audit)

```sql
SELECT *
FROM machines
RIGHT JOIN employees
    ON machines.device_id = employees.device_id;
```

* **Observed Result:** The final row returned **`areyes`** in the `username` column (with `NULL` in `machines` fields where no device was mapped).
* **Security Analysis:**
  * `RIGHT JOIN` preserves **all rows from the right table (`employees`)**, regardless of whether a matching `device_id` exists in `machines`.
  * Rows returning `NULL` on the `machines` side (such as employee **`areyes`**) highlight personnel who have not yet been provisioned an official managed workstation—or whose device assignment is missing from the asset database, requiring IAM/CMDB verification.

---

### Task 3 — Employee Authentication Log Correlation (`INNER JOIN` on `username`)

```sql
SELECT *
FROM employees
INNER JOIN log_in_attempts
    ON employees.username = log_in_attempts.username;
```

* **Observed Result:** Returned **200 records** linking `employees` with `log_in_attempts`.
* **Security Analysis:**
  * Joining `employees` and `log_in_attempts` on `employees.username = log_in_attempts.username` enriches raw authentication logs with organizational context (employee ID, department, office location).
  * This correlation enables analysts to verify which login attempts correspond to legitimate internal staff, track authentication patterns tied to compromised departments, and separate authorized employee sessions from external or unrecognized usernames.

---

## 3. Key Security Takeaways

1. **Hunting Asset Blind Spots with `LEFT JOIN` (`NULL` Detection):**
   * `INNER JOIN` hides unmatched records by design. Using `LEFT JOIN` (and checking `WHERE employees.device_id IS NULL`) is essential for **attack surface visibility**, exposing unmanaged, orphaned, or shadow endpoints that often escape routine patching and EDR deployment.
2. **Production Query Standardization (Avoid `SELECT *`):**
   * While `SELECT *` is convenient for exploratory lab verification, production security queries and SIEM/reporting pipelines should **explicitly specify required columns** (e.g., `machines.device_id, machines.operating_system, employees.username, employees.department`). Explicit column lists reduce memory/network overhead, optimize query performance, and eliminate duplicate join-key columns (`device_id` or `username` appearing twice) in downstream audit outputs.

```sql
-- Recommended production-hardened query pattern (explicit columns, no SELECT *)
SELECT
    m.device_id,
    m.operating_system,
    m.OS_patch_date,
    e.username,
    e.department,
    e.office
FROM machines AS m
LEFT JOIN employees AS e
    ON m.device_id = e.device_id;
```

---

## 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)

### 1. Tổng quan dự án (Project Overview)

Trong quá trình điều tra một sự cố an ninh mạng khiến nhiều máy trạm trong tổ chức bị xâm phạm, dữ liệu phục vụ điều tra và quản lý tài sản bị phân mảnh trên 3 bảng quan hệ (`machines`, `employees`, `log_in_attempts`) thuộc cơ sở dữ liệu MariaDB `organization`. Do không có một bảng đơn lẻ nào chứa đầy đủ mối liên hệ giữa thiết bị phần cứng, nhân sự sở hữu và lịch sử xác thực, các phép nối quan hệ SQL (`INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`) đã được thực thi thông qua hai khóa chung (`device_id` và `username`). Bài phân tích này giúp đối chiếu quyền sở hữu thiết bị CNTT, phát hiện máy trạm vô chủ hoặc nhân viên chưa được cấp phát thiết bị, đồng thời truy vết lịch sử đăng nhập của nhân sự nội bộ.

* **Cơ sở dữ liệu & Bảng:** `organization` (`machines`, `employees`, `log_in_attempts`)
* **Khóa nối (Join Keys):** `device_id` (`machines` ↔ `employees`), `username` (`employees` ↔ `log_in_attempts`)
* **Tệp SQL đi kèm:** [`sql-joins-investigation.sql`](./sql-joins-investigation.sql)

---

### 2. Chi tiết truy vấn & Phân tích bảo mật (SQL Join Execution & Security Analysis)

#### Nhiệm vụ 1 — Đối chiếu Thiết bị với Chủ sở hữu (`INNER JOIN` trên `device_id`)

```sql
SELECT *
FROM machines
INNER JOIN employees
    ON machines.device_id = employees.device_id;
```

* **Kết quả thực tế:** Trả về **185 bản ghi** khớp giữa bảng `machines` và `employees`.
* **Phân tích bảo mật:**
  * Phép nối `INNER JOIN` chỉ giữ lại các bản ghi có `device_id` tồn tại ở **cả hai bảng**, giúp xác định chính xác nhân viên nào đang quản lý từng máy trạm. Khi xảy ra lây nhiễm mã độc, đội ứng phó có thể khoanh vùng nhanh máy trạm và tài khoản người dùng liên quan để cô lập kịp thời.
  * **Lý do dùng ký pháp chấm (`table.column`):** Cả hai bảng `machines` và `employees` đều có cột tên `device_id`. Việc viết rõ `machines.device_id = employees.device_id` giúp tránh lỗi nhập nhằng cột trùng tên (*ambiguous column error*) trong SQL.

---

#### Nhiệm vụ 2 — Kiểm toán Thiết bị vô chủ & Nhân sự thiếu thiết bị (`LEFT JOIN` vs. `RIGHT JOIN`)

##### Truy vấn 1 (`LEFT JOIN` — Kiểm toán ưu tiên toàn bộ phần cứng)

```sql
SELECT *
FROM machines
LEFT JOIN employees
    ON machines.device_id = employees.device_id;
```

* **Kết quả thực tế:** Bản ghi cuối cùng trả về giá trị **`NULL`** ở cột `username` (và các cột thuộc bảng `employees`).
* **Phân tích bảo mật:**
  * `LEFT JOIN` giữ lại **toàn bộ bản ghi của bảng bên trái (`machines`)**, ghép thông tin nhân viên nếu khớp và điền `NULL` nếu không tìm thấy bản ghi tương ứng ở bảng `employees`.
  * Những dòng có `username` là `NULL` giúp phát hiện ngay các máy móc chưa được bàn giao, thiết bị bị bỏ sót trong khâu quản lý tài sản hoặc thiết bị bóng ma (**Shadow / Orphaned IT assets**) — đây là những điểm mù dễ thiếu bản vá bảo mật và công cụ EDR.

##### Truy vấn 2 (`RIGHT JOIN` — Kiểm toán ưu tiên toàn bộ nhân sự)

```sql
SELECT *
FROM machines
RIGHT JOIN employees
    ON machines.device_id = employees.device_id;
```

* **Kết quả thực tế:** Bản ghi cuối cùng trả về **`areyes`** ở cột `username`.
* **Phân tích bảo mật:**
  * `RIGHT JOIN` giữ lại **toàn bộ bản ghi của bảng bên phải (`employees`)** kể cả khi nhân viên đó không có mã thiết bị khớp trong bảng `machines`.
  * Những dòng trả về `NULL` ở phía bảng `machines` (như trường hợp tài khoản **`areyes`**) giúp rà soát nhân viên chưa được cấp phát máy trạm chính thức hoặc chưa được cập nhật ánh xạ tài sản trong hệ thống CMDB/IAM.

---

#### Nhiệm vụ 3 — Đối chiếu Hồ sơ Nhân sự với Nhật ký Đăng nhập (`INNER JOIN` trên `username`)

```sql
SELECT *
FROM employees
INNER JOIN log_in_attempts
    ON employees.username = log_in_attempts.username;
```

* **Kết quả thực tế:** Trả về **200 bản ghi** liên kết giữa bảng `employees` và `log_in_attempts`.
* **Phân tích bảo mật:**
  * Việc nối `employees` và `log_in_attempts` qua khóa `employees.username = log_in_attempts.username` bổ sung ngữ cảnh tổ chức (phòng ban, văn phòng) vào nhật ký xác thực thô.
  * Nhờ đó, chuyên viên bảo mật xác minh được các phiên đăng nhập xuất phát từ tài khoản nhân viên nội bộ hợp lệ và đối chiếu nhanh hoạt động đăng nhập tại các phòng ban có máy trạm bị ảnh hưởng.

---

### 3. Bài học thực tiễn (Key Security Takeaways)

1. **Vai trò của `LEFT JOIN` trong săn tìm điểm mù tài sản (`NULL` records):**
   * `INNER JOIN` tự động loại bỏ các bản ghi không khớp nên có thể che khuất lỗ hổng kiểm kê. Sử dụng `LEFT JOIN` (kết hợp lọc `NULL`) là kỹ thuật cốt lõi để phát hiện thiết bị vô chủ, phần cứng chưa thu hồi hoặc thiếu quản lý.
2. **Chuẩn hóa truy vấn thực tế (Hạn chế dùng `SELECT *`):**
   * Trong môi trường vận hành thực tế, thay vì dùng `SELECT *`, chuyên viên nên **chỉ định rõ tên từng cột cần thiết** (ví dụ `m.device_id, m.operating_system, e.username, e.department`) để tối ưu hiệu năng truy vấn, giảm tải truyền dữ liệu và tránh tình trạng trùng lặp cột khóa (`device_id`, `username`) trong kết quả đầu ra.
