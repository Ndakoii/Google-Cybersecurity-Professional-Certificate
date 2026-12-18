# Import, Parse, and Update Security Log Text Files in Python
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 4: Python in Practice)
- **Date:** December 18, 2026
- **Tools Used:** Python 3, Jupyter Notebook, File I/O (`with open()`, `.read()`, `.write()`), String Splitting (`.split()`)
- **Focus Areas:** Security Log Ingestion (`login.txt`), Append Missing Log Entries, Allow-List File Creation (`allow_list.txt`)
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Used Python's `with open()` context manager to safely read, parse, append, and write cybersecurity text files. Read `login.txt` into a string, converted it into a whitespace-separated list of fields using `.split()`, appended a missing login record (`jrafael`) in `"a"` mode, and created a new `allow_list.txt` file containing authorized IP addresses using `"w"` mode.

## Python Code Implementation
```python
# Part 1: Read & Parse login.txt
import_file = "login.txt"
with open(import_file, "r") as file:
    text = file.read()
print(text.split())

# Part 2: Append Missing Entry to login.txt
missing_entry = "jrafael,192.168.243.140,4:56:27,2022-05-09"
with open(import_file, "a") as file:
    file.write(missing_entry)

# Part 3: Create & Verify allow_list.txt
allow_file = "allow_list.txt"
ip_addresses = "192.168.218.160 192.168.97.225 192.168.145.158 192.168.108.13 192.168.60.153 192.168.96.200 192.168.247.153 192.168.3.252 192.168.116.187 192.168.15.110 192.168.39.246"

with open(allow_file, "w") as file:
    file.write(ip_addresses)

with open(allow_file, "r") as file:
    print(file.read())
```

## File Operations Summary

| Mode | Method | Target File | Purpose |
| :--- | :--- | :--- | :--- |
| **`"r"`** (Read) | `.read()` / `.split()` | `login.txt` | Reads log contents into a string and splits whitespace-separated fields into a list |
| **`"a"`** (Append) | `.write()` | `login.txt` | Adds the missing `jrafael` entry to the end without overwriting |
| **`"w"`** (Write) | `.write()` | `allow_list.txt` | Creates/overwrites the file with allowed IP addresses |

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Nhập, Phân tích và Cập nhật Tệp Nhật ký Văn bản bằng Python
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 4: Thực hành Python)
- **Ngày thực hiện:** 18/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Thao tác tệp (`with open()`, `.read()`, `.write()`), Tách chuỗi (`.split()`)
- **Trọng tâm:** Đọc tệp nhật ký (`login.txt`), Bổ sung bản ghi thiếu, Tạo tệp danh sách IP hợp lệ (`allow_list.txt`)
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Sử dụng cấu trúc `with open()` trong Python để đọc, phân tích, nối thêm và tạo mới các tệp văn bản bảo mật một cách an toàn. Đọc dữ liệu từ `login.txt`, chuyển sang danh sách các trường được phân tách bằng khoảng trắng bằng `.split()`, bổ sung bản ghi đăng nhập bị thiếu (`jrafael`) ở chế độ `"a"`, và tạo tệp `allow_list.txt` chứa danh sách địa chỉ IP được phép truy cập bằng chế độ `"w"`.

## Tóm tắt Chế độ Thao tác Tệp

| Chế độ | Phương thức | Tệp đích | Mục đích |
| :--- | :--- | :--- | :--- |
| **`"r"`** (Đọc) | `.read()` / `.split()` | `login.txt` | Đọc nội dung nhật ký thành chuỗi và tách các trường theo khoảng trắng thành danh sách |
| **`"a"`** (Nối thêm) | `.write()` | `login.txt` | Thêm bản ghi `jrafael` vào cuối tệp mà không ghi đè |
| **`"w"`** (Ghi) | `.write()` | `allow_list.txt` | Tạo/ghi đè tệp với danh sách IP được cấp quyền |
