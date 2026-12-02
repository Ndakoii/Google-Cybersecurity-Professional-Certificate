# Portfolio Activity: Apply Filters to SQL Queries

**Course:** Course 4 — *Tools of the Trade: Linux and SQL*  
**Activity:** *Apply Filters to SQL Queries*  
**Focus Areas:** SQL Security Filtering (`WHERE`, `AND`, `OR`, `NOT`, `LIKE`), Authentication Log Analysis, Endpoint Update Scoping  
**Language:** English (Primary) | Vietnamese Translation Below  
**Status:** `Completed`  

---

## 1. Project Description

As a cybersecurity analyst investigating potential security incidents and managing system updates, I queried the organization's `log_in_attempts` and `employees` database tables using SQL. By applying targeted `WHERE` clauses with logical (`AND`, `OR`, `NOT`) and pattern-matching (`LIKE`) operators, I isolated suspicious authentication events—such as after-hours failed logins, activity on specific incident dates, and logins originating outside Mexico—and accurately identified employee workstations requiring security patches.

---

## 2. Retrieve After Hours Failed Login Attempts

```sql
SELECT *
FROM log_in_attempts
WHERE login_time > '18:00'
  AND success = FALSE;
```

* **Query Analysis:** This query filters the `log_in_attempts` table by combining two conditions with the **`AND`** operator so that only records satisfying **both** criteria are returned:
  * `login_time > '18:00'` isolates authentication events occurring strictly after regular business hours (18:00).
  * `success = FALSE` (represented as `0` in SQL dialects that store booleans numerically) captures unsuccessful login attempts.
* **Security Purpose:** Detecting failed login attempts outside working hours helps analysts spot potential brute-force attacks, credential stuffing, or unauthorized off-hours access attempts.

---

## 3. Retrieve Login Attempts on Specific Dates

```sql
SELECT *
FROM log_in_attempts
WHERE login_date = '2022-05-09'
   OR login_date = '2022-05-08';
```

* **Query Analysis:** This query uses the **`OR`** operator on the `login_date` column to retrieve every login attempt recorded on either `'2022-05-08'` or `'2022-05-09'`. Because `OR` evaluates to true when at least one condition matches, all events across both dates are consolidated into a single result set.
* **Security Purpose:** Narrowing authentication logs to exact dates surrounding a suspected security incident allows analysts to reconstruct the attack timeline and correlate anomalous activity with other alerts.

---

## 4. Retrieve Login Attempts Outside of Mexico

```sql
SELECT *
FROM log_in_attempts
WHERE NOT country LIKE 'MEX%';
```

* **Query Analysis:** This query combines **`NOT`**, **`LIKE`**, and the **`%`** wildcard to filter the `country` column. Because the log data records the country inconsistently as both `'MEX'` and `'MEXICO'`, the pattern `'MEX%'` matches any string starting with `MEX`, and `NOT` inverts the match to exclude all domestic Mexican entries.
* **Security Purpose:** Isolating authentication attempts originating outside the expected geographic operating region (`MEX` / `MEXICO`) highlights potentially unauthorized foreign access or compromised credentials.

---

## 5. Retrieve Employees in Marketing

```sql
SELECT *
FROM employees
WHERE department = 'Marketing'
  AND office LIKE 'East%';
```

* **Query Analysis:** This query uses **`AND`** to enforce two filters simultaneously on the `employees` table: `department = 'Marketing'` selects only Marketing staff, while `office LIKE 'East%'` uses the `%` wildcard to match all office locations within the `East` building wing (e.g., `East-100`, `East-220`).
* **Security Purpose:** Pinpointing specific teams by department and physical building cluster enables IT security teams to schedule and deploy targeted workstation updates efficiently.

---

## 6. Retrieve Employees in Finance or Sales

```sql
SELECT *
FROM employees
WHERE department = 'Finance'
   OR department = 'Sales';
```

* **Query Analysis:** This query applies the **`OR`** operator across the same `department` column to return records for employees assigned to either `'Finance'` or `'Sales'`. Any row matching one of the two department names is included in the output.
* **Security Purpose:** Grouping two high-priority business departments in a single query streamlines scoping for urgent security patches and vulnerability remediation rollouts.

---

## 7. Retrieve All Employees Not in IT

```sql
SELECT *
FROM employees
WHERE NOT department = 'Information Technology';
```

* **Query Analysis:** This query places the **`NOT`** operator before `department = 'Information Technology'` to exclude IT department personnel from the query output while returning employees across every other department.
* **Security Purpose:** Because the `Information Technology` department has already received its security updates, excluding it produces an accurate, non-redundant list of remaining employee machines that still require patching.

---

## 8. Summary

Applying SQL filtering operators—including `AND`, `OR`, `NOT`, `LIKE` with wildcards, and date/time comparisons—significantly improves the speed and precision of security investigations and system administration. During incident response, these filters rapidly isolate suspicious after-hours failed logins, specific breach-window dates, and out-of-region access attempts from large authentication logs. Simultaneously, targeted employee queries allow security teams to scope and prioritize patch deployments cleanly across departments and office buildings, reducing overall organizational risk.

---

## 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)

### 1. Mô tả dự án (Project Description)

Với vai trò là chuyên viên phân tích an ninh mạng điều tra các sự cố bảo mật tiềm ẩn và quản lý cập nhật hệ thống, tôi đã sử dụng SQL để truy vấn bảng nhật ký đăng nhập (`log_in_attempts`) và bảng danh sách nhân viên (`employees`) của tổ chức. Bằng cách kết hợp mệnh đề `WHERE` với các toán tử logic (`AND`, `OR`, `NOT`) và toán tử khớp mẫu (`LIKE`), tôi đã khoanh vùng chính xác các sự kiện xác thực đáng ngờ—như đăng nhập thất bại ngoài giờ làm việc, lưu lượng trong các ngày xảy ra sự cố và truy cập từ bên ngoài Mexico—đồng thời xác định đúng danh sách máy tính nhân viên cần vá lỗi bảo mật.

---

### 2. Truy xuất các lần đăng nhập thất bại ngoài giờ làm việc (Retrieve After Hours Failed Login Attempts)

```sql
SELECT *
FROM log_in_attempts
WHERE login_time > '18:00'
  AND success = FALSE;
```

* **Phân tích truy vấn:** Câu lệnh lọc bảng `log_in_attempts` bằng cách kết hợp hai điều kiện thông qua toán tử **`AND`** để chỉ trả về các bản ghi thỏa mãn **đồng thời cả hai** tiêu chí:
  * `login_time > '18:00'` lọc các sự kiện đăng nhập diễn ra sau giờ hành chính (sau 18:00).
  * `success = FALSE` (hoặc `0` trong các hệ quản trị CSDL biểu diễn giá trị boolean sai bằng số) thu thập các lần đăng nhập không thành công.
* **Mục đích bảo mật:** Phát hiện các lần đăng nhập thất bại ngoài giờ giúp chuyên viên nhận diện sớm nguy cơ tấn công dò mật khẩu (brute-force), nhồi thông tin đăng nhập (credential stuffing) hoặc truy cập trái phép ngoài giờ.

---

### 3. Truy xuất các lần đăng nhập trong những ngày cụ thể (Retrieve Login Attempts on Specific Dates)

```sql
SELECT *
FROM log_in_attempts
WHERE login_date = '2022-05-09'
   OR login_date = '2022-05-08';
```

* **Phân tích truy vấn:** Câu lệnh sử dụng toán tử **`OR`** trên cột `login_date` để lấy toàn bộ lượt đăng nhập phát sinh vào một trong hai ngày nghi vấn là `'2022-05-08'` hoặc `'2022-05-09'`. Chỉ cần một trong hai điều kiện đúng, bản ghi sẽ được đưa vào kết quả.
* **Mục đích bảo mật:** Thu hẹp nhật ký xác thực đúng vào khung ngày xoay quanh sự cố nghi ngờ giúp tái dựng dòng thời gian tấn công và đối chiếu với các cảnh báo bảo mật khác.

---

### 4. Truy xuất các lần đăng nhập bên ngoài Mexico (Retrieve Login Attempts Outside of Mexico)

```sql
SELECT *
FROM log_in_attempts
WHERE NOT country LIKE 'MEX%';
```

* **Phân tích truy vấn:** Câu lệnh kết hợp **`NOT`**, **`LIKE`** và ký tự đại diện **`%`** để lọc cột `country`. Do dữ liệu log lưu tên quốc gia không đồng nhất dưới cả hai dạng `'MEX'` và `'MEXICO'`, mẫu `'MEX%'` sẽ khớp với mọi chuỗi bắt đầu bằng `MEX`, và `NOT` đảo ngược điều kiện để loại trừ hoàn toàn các lượt đăng nhập từ Mexico.
* **Mục đích bảo mật:** Tách riêng các nỗ lực đăng nhập xuất phát từ bên ngoài khu vực địa lý hoạt động hợp lệ (`MEX` / `MEXICO`) giúp phát hiện truy cập trái phép từ nước ngoài hoặc tài khoản bị đánh cắp.

---

### 5. Truy xuất nhân viên thuộc phòng Marketing (Retrieve Employees in Marketing)

```sql
SELECT *
FROM employees
WHERE department = 'Marketing'
  AND office LIKE 'East%';
```

* **Phân tích truy vấn:** Câu lệnh dùng **`AND`** để áp dụng đồng thời hai bộ lọc trên bảng `employees`: `department = 'Marketing'` chọn nhân viên phòng Marketing, trong khi `office LIKE 'East%'` sử dụng ký tự đại diện `%` để khớp mọi phòng làm việc thuộc cụm văn phòng tòa nhà `East`.
* **Mục đích bảo mật:** Khoanh vùng chính xác theo phòng ban và cụm tòa nhà giúp đội ngũ kỹ thuật triển khai cập nhật bảo mật cho thiết bị đầu cuối có trọng tâm và nhanh chóng.

---

### 6. Truy xuất nhân viên thuộc phòng Finance hoặc Sales (Retrieve Employees in Finance or Sales)

```sql
SELECT *
FROM employees
WHERE department = 'Finance'
   OR department = 'Sales';
```

* **Phân tích truy vấn:** Câu lệnh dùng toán tử **`OR`** trên cùng cột `department` để trả về toàn bộ nhân viên thuộc một trong hai bộ phận `'Finance'` hoặc `'Sales'`.
* **Mục đích bảo mật:** Gom nhóm hai phòng ban ưu tiên cao trong cùng một truy vấn giúp lập danh sách đối tượng cần vá lỗi bảo mật nhanh và chính xác.

---

### 7. Truy xuất toàn bộ nhân viên không thuộc bộ phận IT (Retrieve All Employees Not in IT)

```sql
SELECT *
FROM employees
WHERE NOT department = 'Information Technology';
```

* **Phân tích truy vấn:** Câu lệnh đặt toán tử **`NOT`** trước điều kiện `department = 'Information Technology'` nhằm loại trừ toàn bộ nhân sự thuộc bộ phận CNTT và xuất danh sách các phòng ban còn lại.
* **Mục đích bảo mật:** Vì bộ phận `Information Technology` đã hoàn tất cập nhật thiết bị, việc loại trừ nhóm này giúp xuất ra danh sách chính xác những bộ phận còn lại vẫn cần triển khai bản vá, tránh trùng lặp công việc.

---

### 8. Tóm tắt kết quả (Summary)

Việc vận dụng các bộ lọc SQL—bao gồm `AND`, `OR`, `NOT`, `LIKE` kết hợp ký tự đại diện và so sánh ngày/giờ—giúp nâng cao đáng kể tốc độ và độ chính xác trong điều tra sự cố an ninh mạng cũng như quản trị hệ thống. Trong công tác ứng phó sự cố, các bộ lọc này nhanh chóng tách lọc hành vi đăng nhập thất bại ngoài giờ, sự kiện trong ngày nghi vấn và truy cập ngoài vùng địa lý từ tập nhật ký lớn. Đồng thời, truy vấn bảng nhân viên giúp đội ngũ bảo mật khoanh vùng và điều phối quá trình vá lỗi thiết bị chuẩn xác theo từng phòng ban và tòa nhà, góp phần giảm thiểu rủi ro toàn hệ thống.
