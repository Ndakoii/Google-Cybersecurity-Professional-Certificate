# Create Iterative Loops for Network Triage & Employee ID Generation
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 2: Write Effective Python Code)
- **Date:** December 16, 2026
- **Tools Used:** Python 3, Jupyter Notebook, Iterative Loops (`for`, `while`), `range()`, Loop Control (`break`), Conditionals (`if`/`else`)
- **Focus Areas:** Connection Attempt Logging, IP Allow-List Auditing with Incident Breakpoints, Automated Employee ID Provisioning
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Implemented `for` and `while` loops in Python to automate repetitive security and administrative workflows: logging repeated failed network connection attempts, auditing login IP lists against an allow list with immediate `break` termination on unauthorized access, and provisioning sequential Sales employee IDs (`5000`–`5150`) with threshold alerts.

## Python Code Implementation
```python
# Part 1: Track Failed Network Connection Attempts with a while Loop
connection_attempts = 0
while connection_attempts < 3:
    print("Connection could not be established.")
    connection_attempts = connection_attempts + 1

# Part 2: Audit Login IPs Against an Allow List & Halt on Unauthorized Access
allow_list = ["192.168.243.140", "192.168.205.12", "192.168.151.162", "192.168.178.71",
              "192.168.86.232", "192.168.3.24", "192.168.170.243", "192.168.119.173"]
ip_addresses = ["192.168.142.245", "192.168.109.50", "192.168.86.232", "192.168.131.147",
                "192.168.205.12", "192.168.200.48"]

for i in ip_addresses:
    if i in allow_list:
        print("IP address is allowed")
    else:
        print("IP address is not allowed. Further investigation of login activity required")
        break

# Part 3: Generate Unique Sales Employee IDs (5000 to 5150, divisible by 5)
i = 5000
while i <= 5150:
    print(i)
    if i == 5100:
        print("Only 10 valid employee ids remaining")
    i = i + 5
```

## Loop Constructs & Security Use-Case Comparison

| Construct / Mechanism | Termination Condition | Security Automation Use Case |
| :--- | :--- | :--- |
| **`for i in range(n)`** | Completes after `n` fixed iterations | Replaying or logging a known count of connection retries. |
| **`while condition:`** | Runs until Boolean condition evaluates to `False` | Monitoring dynamic counters or generating bounded ID ranges (`5000`–`5150`). |
| **`for i in list:` + `if/else`** | Traverses every element in a sequence | Auditing batches of source IP addresses against an authorized `allow_list`. |
| **`break` statement** | Immediately exits the enclosing loop | Halting processing upon detecting an unauthorized IP to trigger incident triage. |

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Xây dựng Vòng lặp trong Python cho Phân loại Truy cập Mạng & Cấp mã Nhân viên
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 2: Viết mã Python Hiệu quả)
- **Ngày thực hiện:** 16/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Vòng lặp (`for`, `while`), Hàm `range()`, Điều khiển vòng lặp (`break`), Câu lệnh điều kiện (`if`/`else`)
- **Trọng tâm:** Ghi nhận nỗ lực kết nối mạng, Kiểm tra danh sách IP hợp lệ kèm ngắt cảnh báo sự cố, Cấp phát mã nhân viên tự động
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Triển khai vòng lặp `for` và `while` trong Python để tự động hóa các tác vụ lặp lại trong vận hành bảo mật và quản trị: ghi nhận số lần kết nối mạng thất bại, đối chiếu danh sách IP đăng nhập với danh sách cho phép (`allow_list`) kèm lệnh ngắt `break` ngay khi phát hiện truy cập trái phép, và sinh tự động mã nhân viên phòng Kinh doanh (`5000`–`5150`) có cảnh báo ngưỡng.

## Mã Nguồn Python Thực thi
```python
# Phần 1: Theo dõi các lần thử kết nối mạng thất bại bằng vòng lặp while
connection_attempts = 0
while connection_attempts < 3:
    print("Connection could not be established.")
    connection_attempts = connection_attempts + 1

# Phần 2: Kiểm tra IP đăng nhập với Allow List & Dừng ngay khi phát hiện IP trái phép
allow_list = ["192.168.243.140", "192.168.205.12", "192.168.151.162", "192.168.178.71",
              "192.168.86.232", "192.168.3.24", "192.168.170.243", "192.168.119.173"]
ip_addresses = ["192.168.142.245", "192.168.109.50", "192.168.86.232", "192.168.131.147",
                "192.168.205.12", "192.168.200.48"]

for i in ip_addresses:
    if i in allow_list:
        print("IP address is allowed")
    else:
        print("IP address is not allowed. Further investigation of login activity required")
        break

# Phần 3: Sinh mã nhân viên phòng Kinh doanh (5000 đến 5150, chia hết cho 5)
i = 5000
while i <= 5150:
    print(i)
    if i == 5100:
        print("Only 10 valid employee ids remaining")
    i = i + 5
```

## So sánh Cấu trúc Vòng lặp & Ứng dụng Bảo mật

| Cấu trúc / Cơ chế | Điều kiện dừng | Ứng dụng trong Tự động hóa Bảo mật |
| :--- | :--- | :--- |
| **`for i in range(n)`** | Kết thúc sau `n` lần lặp xác định trước | Ghi nhận hoặc mô phỏng số lần thử kết nối mạng cố định. |
| **`while condition:`** | Lặp cho đến khi biểu thức điều kiện trả về `False` | Theo dõi biến đếm động hoặc sinh dải mã định danh có giới hạn (`5000`–`5150`). |
| **`for i in list:` + `if/else`** | Duyệt qua toàn bộ phần tử trong danh sách | Kiểm toán hàng loạt địa chỉ IP nguồn đối chiếu với `allow_list`. |
| **Lệnh `break`** | Thoát ngay lập tức khỏi vòng lặp hiện tại | Ngắt quy trình ngay khi phát hiện IP trái phép để chuyển sang điều tra sự cố. |
