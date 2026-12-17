# String Manipulation for Employee IDs, Device IDs, and URL Parsing
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 4: Python in Practice)
- **Date:** December 17, 2026
- **Tools Used:** Python 3, Jupyter Notebook, String Methods (`str()`, `len()`, `.index()`), Indexing & Slicing
- **Focus Areas:** Employee ID Standardization, Device ID Character Extraction, Dynamic URL Component Parsing
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Applied Python string conversion, concatenation, indexing, slicing, and `.index()` lookups to standardize security identifiers and parse network URLs. Converted numeric employee IDs into five-character standardized strings, extracted specific characters and prefixes from device IDs, and dynamically isolated the protocol (`https://`), domain extension (`.com`), and website name (`exampleURL1`) from a target URL.

## Python Code Implementation
```python
# Part 1: Standardize Employee ID Length
employee_id = 4186
employee_id = str(employee_id)
if len(employee_id) < 5:
    employee_id = "E" + employee_id
print(employee_id)  # Output: E4186

# Part 2: Extract Characters & Slices from Device ID
device_id = "r262c36"
print(device_id[3])    # Output: 2
print(device_id[0:3])  # Output: r26

# Part 3: Dynamically Parse URL Components
url = "https://exampleURL1.com"
print(url[0:8])          # Output: https://
ind = url.index(".com")  # Returns 19
print(url[ind:ind+4])    # Output: .com
print(url[8:ind])        # Output: exampleURL1
```

## String Operations & Output Summary

| Task | Operation / Expression | Output | Security Use Case |
| :--- | :--- | :--- | :--- |
| **ID Conversion** | `str(4186)` | `"4186"` (`<class 'str'>`) | Enables length checks and prefix formatting |
| **ID Standardization** | `"E" + employee_id` | `"E4186"` | Enforces 5-character employee ID policy |
| **Device Indexing/Slicing** | `device_id[3]`, `device_id[0:3]` | `"2"`, `"r26"` | Extracts hardware codes from asset tags |
| **URL Parsing** | `url[0:8]`, `url[ind:ind+4]`, `url[8:ind]` | `"https://"`, `".com"`, `"exampleURL1"` | Isolates protocol, TLD, and domain for threat triage |

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Xử lý Chuỗi trong Python cho Mã Nhân viên, Mã Thiết bị và Phân tích URL
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 4: Thực hành Python)
- **Ngày thực hiện:** 17/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Phương thức chuỗi (`str()`, `len()`, `.index()`), Chỉ mục & Cắt chuỗi (Indexing & Slicing)
- **Trọng tâm:** Chuẩn hóa mã nhân viên, Trích xuất ký tự từ mã thiết bị, Phân tách thành phần URL động
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Áp dụng chuyển đổi kiểu dữ liệu, nối chuỗi, đánh chỉ mục, cắt chuỗi và phương thức `.index()` trong Python để chuẩn hóa các mã định danh bảo mật và phân tích URL. Chuyển đổi mã nhân viên dạng số sang chuỗi 5 ký tự chuẩn hóa, trích xuất ký tự/tiền tố từ mã thiết bị, và tách động giao thức (`https://`), phần mở rộng tên miền (`.com`) cùng tên trang web (`exampleURL1`) từ URL mục tiêu.

## Mã Nguồn Python Thực thi
```python
# Phần 1: Chuẩn hóa độ dài mã nhân viên
employee_id = 4186
employee_id = str(employee_id)
if len(employee_id) < 5:
    employee_id = "E" + employee_id
print(employee_id)  # Kết quả: E4186

# Phần 2: Trích xuất ký tự & chuỗi con từ mã thiết bị
device_id = "r262c36"
print(device_id[3])    # Kết quả: 2
print(device_id[0:3])  # Kết quả: r26

# Phần 3: Phân tách động các thành phần URL
url = "https://exampleURL1.com"
print(url[0:8])          # Kết quả: https://
ind = url.index(".com")  # Trả về 19
print(url[ind:ind+4])    # Kết quả: .com
print(url[8:ind])        # Kết quả: exampleURL1
```

## Tóm tắt Thao tác Chuỗi & Kết quả

| Tác vụ | Thao tác / Biểu thức | Kết quả | Ứng dụng Bảo mật |
| :--- | :--- | :--- | :--- |
| **Chuyển đổi mã** | `str(4186)` | `"4186"` (`<class 'str'>`) | Hỗ trợ kiểm tra độ dài và thêm tiền tố |
| **Chuẩn hóa mã** | `"E" + employee_id` | `"E4186"` | Đảm bảo quy chuẩn mã nhân viên 5 ký tự |
| **Trích xuất mã thiết bị** | `device_id[3]`, `device_id[0:3]` | `"2"`, `"r26"` | Tách thông số phần cứng từ mã tài sản |
| **Phân tách URL** | `url[0:8]`, `url[ind:ind+4]`, `url[8:ind]` | `"https://"`, `".com"`, `"exampleURL1"` | Cô lập giao thức, tên miền cấp cao và domain để phân tích |
