# Define and Call Functions for Security Alerts & Allow-List Formatting
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 3: Work with Strings and Lists)
- **Date:** December 17, 2026
- **Tools Used:** Python 3, Jupyter Notebook, User-Defined Functions (`def`), `for` Loops, String Concatenation (`+`)
- **Focus Areas:** Reusable Security Alert Functions, List-to-String Conversion, Delimiter Formatting
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Defined and called custom Python functions to automate repetitive security messaging and data formatting tasks. Built an `alert()` function incorporating a `for` loop to issue repeated investigation notices, and developed a `list_to_string()` function that iterates through an approved username allow list and concatenates entries into a readable comma-separated string.

## Python Code Implementation
```python
# Part 1: Reusable Security Alert Function
def alert():
    for i in range(3):
        print("Potential security issue. Investigate further.")

alert()

# Part 2: Convert Approved Username Allow List to a Readable String
def list_to_string():
    username_list = ["elarson", "bmoreno", "tshah", "sgilmore", "eraab", "gesparza", "alevitsk", "wjaffrey"]
    sum_variable = ""

    for i in username_list:
        sum_variable = sum_variable + i + ", "

    print(sum_variable)

list_to_string()
```

## Function Design & Output Analysis

| Function Name | Core Logic | Output Behavior |
| :--- | :--- | :--- |
| **`alert()`** (v1) | Single `print()` statement | Displays the alert message once when called. |
| **`alert()`** (v2) | `for i in range(3):` + `print()` | Repeats the security alert three times per call. |
| **`list_to_string()`** (concat) | `sum_variable = sum_variable + i` | Merges usernames into one continuous string without separators. |
| **`list_to_string()`** (delimited) | `sum_variable = sum_variable + i + ", "` | Produces a comma-and-space separated string (`..., wjaffrey, `). |

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Định nghĩa và Gọi Hàm trong Python cho Cảnh báo Bảo mật & Định dạng Danh sách
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 3: Làm việc với Chuỗi và Danh sách)
- **Ngày thực hiện:** 17/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Hàm tự định nghĩa (`def`), Vòng lặp `for`, Nối chuỗi (`+`)
- **Trọng tâm:** Tái sử dụng hàm cảnh báo bảo mật, Chuyển đổi danh sách sang chuỗi, Định dạng dấu phân cách
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Xây dựng và gọi các hàm Python tự định nghĩa nhằm tự động hóa việc xuất thông báo cảnh báo lặp lại và chuẩn hóa dữ liệu tài khoản. Tạo hàm `alert()` kết hợp vòng lặp `for` để phát cảnh báo điều tra nhiều lần, và phát triển hàm `list_to_string()` duyệt qua danh sách tài khoản được phép truy cập để nối thành một chuỗi phân cách bằng dấu phẩy dễ đọc.

## Mã Nguồn Python Thực thi
```python
# Phần 1: Hàm cảnh báo bảo mật có thể tái sử dụng
def alert():
    for i in range(3):
        print("Potential security issue. Investigate further.")

alert()

# Phần 2: Chuyển đổi danh sách username hợp lệ sang chuỗi dễ đọc
def list_to_string():
    username_list = ["elarson", "bmoreno", "tshah", "sgilmore", "eraab", "gesparza", "alevitsk", "wjaffrey"]
    sum_variable = ""

    for i in username_list:
        sum_variable = sum_variable + i + ", "

    print(sum_variable)

list_to_string()
```

## Phân tích Thiết kế Hàm & Đầu ra

| Tên hàm | Logic cốt lõi | Hành vi đầu ra |
| :--- | :--- | :--- |
| **`alert()`** (v1) | Một lệnh `print()` đơn | Hiển thị thông báo cảnh báo một lần khi gọi hàm. |
| **`alert()`** (v2) | `for i in range(3):` + `print()` | Lặp lại thông báo cảnh báo bảo mật ba lần mỗi khi gọi. |
| **`list_to_string()`** (nối trực tiếp) | `sum_variable = sum_variable + i` | Ghép tất cả username thành một chuỗi liền không có dấu cách. |
| **`list_to_string()`** (có dấu phân cách) | `sum_variable = sum_variable + i + ", "` | Xuất chuỗi phân cách bằng dấu phẩy và khoảng trắng (`..., wjaffrey, `). |
