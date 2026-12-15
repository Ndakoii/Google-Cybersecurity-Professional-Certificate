# Assign Python Variables & Inspect Data Types
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 1: Introduction to Python)
- **Date:** December 15, 2026
- **Tools Used:** Python 3, Jupyter Notebook, Built-in Functions (`type()`, `print()`), Comparison Operators (`<=`)
- **Focus Areas:** Variable Assignment & Reassignment, Core Python Data Types (`str`, `list`, `int`, `bool`), Login Attempt Threshold Validation
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Practiced creating, updating, and inspecting Python variables to track authentication and device access parameters in a security automation scenario. Verified data types (`str`, `list`, `int`, `bool`) using `type()` and evaluated login attempt thresholds (`login_attempts <= max_logins`) using comparison operators to generate Boolean security states.

## Python Code Implementation
```python
# Track device identifier and approved user allow list
device_id = "72e08x0"
username_list = ["madebowa", "jnguyen", "tbecker", "nhersh", "redwards"]

# Update allow list with a newly authorized user
username_list = ["madebowa", "jnguyen", "tbecker", "nhersh", "redwards", "lpope"]

# Track login limits, current attempts, and authentication status
max_logins = 3
login_attempts = 2
login_status = False

# Inspect variable data types and evaluate login threshold
print("device_id type:", type(device_id))
print("username_list type:", type(username_list))
print("max_logins type:", type(max_logins))
print("login_attempts <= max_logins:", login_attempts <= max_logins)
print("login_status type:", type(login_status))
```

## Security Variables & Data Type Analysis

| Variable Name | Assigned Value | Python Data Type | Security Automation Role |
| :--- | :--- | :--- | :--- |
| `device_id` | `"72e08x0"` | `str` (`<class 'str'>`) | Uniquely identifies the target endpoint protected by an access allow list. |
| `username_list` | `["madebowa", ..., "lpope"]` | `list` (`<class 'list'>`) | Stores and dynamically updates the ordered collection of authorized usernames. |
| `max_logins` | `3` | `int` (`<class 'int'>`) | Defines the maximum failed/total login attempts permitted before lockout. |
| `login_attempts` | `2` (tested with `4`) | `int` (`<class 'int'>`) | Tracks a user's current login counter for comparison against `max_logins`. |
| `login_status` | `False` | `bool` (`<class 'bool'>`) | Represents binary authentication state (`True` = logged in, `False` = logged out). |

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Gán Biến Python & Kiểm tra Kiểu Dữ liệu
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 1: Giới thiệu về Python)
- **Ngày thực hiện:** 15/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Hàm dựng sẵn (`type()`, `print()`), Toán tử so sánh (`<=`)
- **Trọng tâm:** Khởi tạo & Gán lại biến, Các kiểu dữ liệu cốt lõi (`str`, `list`, `int`, `bool`), Kiểm tra ngưỡng số lần đăng nhập
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Thực hành khởi tạo, cập nhật và kiểm tra kiểu dữ liệu của các biến Python để theo dõi thông số xác thực và quyền truy cập thiết bị trong kịch bản tự động hóa bảo mật. Xác minh các kiểu dữ liệu (`str`, `list`, `int`, `bool`) thông qua hàm `type()` và đánh giá ngưỡng số lần đăng nhập (`login_attempts <= max_logins`) bằng toán tử so sánh để xuất trạng thái Boolean.

## Mã Nguồn Python Thực thi
```python
# Theo dõi mã định danh thiết bị và danh sách người dùng được phép truy cập
device_id = "72e08x0"
username_list = ["madebowa", "jnguyen", "tbecker", "nhersh", "redwards"]

# Cập nhật danh sách cho phép với người dùng mới được cấp quyền
username_list = ["madebowa", "jnguyen", "tbecker", "nhersh", "redwards", "lpope"]

# Theo dõi giới hạn đăng nhập, số lần thử hiện tại và trạng thái xác thực
max_logins = 3
login_attempts = 2
login_status = False

# Kiểm tra kiểu dữ liệu biến và đánh giá ngưỡng đăng nhập
print("device_id type:", type(device_id))
print("username_list type:", type(username_list))
print("max_logins type:", type(max_logins))
print("login_attempts <= max_logins:", login_attempts <= max_logins)
print("login_status type:", type(login_status))
```

## Phân tích Biến Bảo mật & Kiểu Dữ liệu

| Tên biến | Giá trị gán | Kiểu dữ liệu Python | Vai trò trong Tự động hóa Bảo mật |
| :--- | :--- | :--- | :--- |
| `device_id` | `"72e08x0"` | `str` (`<class 'str'>`) | Định danh duy nhất thiết bị đầu cuối được bảo vệ bởi danh sách cho phép (allow list). |
| `username_list` | `["madebowa", ..., "lpope"]` | `list` (`<class 'list'>`) | Lưu trữ và cập nhật linh hoạt danh sách các tài khoản người dùng hợp lệ. |
| `max_logins` | `3` | `int` (`<class 'int'>`) | Quy định số lần đăng nhập tối đa cho phép trước khi khóa tài khoản. |
| `login_attempts` | `2` (kiểm thử thêm với `4`) | `int` (`<class 'int'>`) | Theo dõi số lần thử đăng nhập hiện tại của người dùng để đối chiếu với `max_logins`. |
| `login_status` | `False` | `bool` (`<class 'bool'>`) | Biểu diễn trạng thái xác thực nhị phân (`True` = đã đăng nhập, `False` = chưa đăng nhập). |
