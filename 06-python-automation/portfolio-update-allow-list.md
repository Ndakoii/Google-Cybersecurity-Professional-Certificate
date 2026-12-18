# Portfolio Activity: Update a File Through a Python Algorithm
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 4: Python in Practice)
- **Date:** December 18, 2026
- **Tools Used:** Python 3, File I/O (`with open()`, `.read()`, `.write()`), `.split()`, `.join()`, `.remove()`, `for` Loop, Conditionals
- **Focus Areas:** Healthcare Access Control, IP Allow-List Automation, Code Documentation
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Project Description
As a security professional at a healthcare company, I am responsible for maintaining access control to a restricted subnetwork containing personal patient records. Access is governed by an allow list of authorized IP addresses stored in a text file (`allow_list.txt`). In this project, I developed a Python algorithm that automatically reads `allow_list.txt`, cross-references it against a `remove_list` of revoked IP addresses, removes any unauthorized entries, and rewrites the updated allow list back to the file. This automation ensures timely revocation of access and reduces the risk of human error when protecting sensitive healthcare data.

## Step-by-Step Algorithm Breakdown

### 1. Open the file that contains the allow list
```python
import_file = "allow_list.txt"
with open(import_file, "r") as file:
```
Assigned `"allow_list.txt"` to `import_file` and used `with open(import_file, "r") as file:` to open the file in read mode while ensuring Python automatically closes it afterward.

### 2. Read the file contents
```python
ip_addresses = file.read()
```
Called `.read()` on the `file` object to ingest the file contents as a string stored in `ip_addresses`.

### 3. Convert the string into a list
```python
ip_addresses = ip_addresses.split()
```
Used `.split()` to separate the string on whitespace into a list of individual IP addresses.

### 4. Iterate through the remove list
```python
for element in remove_list:
```
Set up a `for` loop with loop variable `element` to iterate through every IP address in `remove_list`.

### 5. Remove IP addresses that are on the remove list
```python
    if element in ip_addresses:
        ip_addresses.remove(element)
```
Checked membership using `if element in ip_addresses:` and deleted matching entries with `.remove(element)`. Applying `.remove()` in this way is possible because there are no duplicate IP addresses in `ip_addresses`.

### 6. Update the file with the revised list of IP addresses
```python
ip_addresses = "\n".join(ip_addresses)

with open(import_file, "w") as file:
    file.write(ip_addresses)
```
Converted the updated list back into a newline-separated string using `"\n".join(ip_addresses)`, then opened `import_file` in write mode (`"w"`) and called `file.write(ip_addresses)` to overwrite the original file.

## Summary
I built a Python algorithm to automate updating an IP allow list (`allow_list.txt`) for a restricted healthcare subnetwork. The algorithm uses `with open()` and `.read()` to safely ingest the file contents as a string, converts the text into a list using `.split()`, iterates through a `remove_list` with a `for` loop, checks for matches with an `if` statement, and removes revoked entries using `.remove()`. Finally, it reconstructs the string with `"\n".join()` and overwrites the original file using `with open(..., "w")` and `.write()`.

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Hoạt động Portfolio: Cập nhật Tệp qua Thuật toán Python
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 4: Thực hành Python)
- **Ngày thực hiện:** 18/12/2026
- **Công cụ sử dụng:** Python 3, Thao tác tệp (`with open()`, `.read()`, `.write()`), `.split()`, `.join()`, `.remove()`, Vòng lặp `for`, Điều kiện
- **Trọng tâm:** Kiểm soát truy cập ngành y tế, Tự động hóa danh sách IP được phép, Tài liệu hóa mã nguồn
- **Trạng thái:** Hoàn thành

## Mô tả Dự án (Project Description)
Trong vai trò chuyên viên bảo mật tại một công ty chăm sóc sức khỏe, tôi chịu trách nhiệm duy trì quyền truy cập vào mạng con hạn chế chứa hồ sơ bệnh nhân. Quyền truy cập được quản lý qua tệp `allow_list.txt`. Tôi đã xây dựng thuật toán Python tự động đọc `allow_list.txt`, đối chiếu với `remove_list`, xóa các IP bị thu hồi và ghi đè lại tệp danh sách mới.

## Phân tích Thuật toán Từng bước (Step-by-Step Algorithm Breakdown)

### 1. Mở tệp chứa danh sách được phép
```python
import_file = "allow_list.txt"
with open(import_file, "r") as file:
```
Gán tên tệp `"allow_list.txt"` cho biến `import_file` và sử dụng `with open(import_file, "r") as file:` để mở tệp ở chế độ đọc, đồng thời đảm bảo Python tự động đóng tệp sau khi hoàn tất.

### 2. Đọc nội dung tệp
```python
ip_addresses = file.read()
```
Gọi phương thức `.read()` trên đối tượng `file` để đọc toàn bộ nội dung tệp thành một chuỗi và lưu vào biến `ip_addresses`.

### 3. Chuyển chuỗi thành danh sách
```python
ip_addresses = ip_addresses.split()
```
Sử dụng `.split()` để tách chuỗi dựa trên khoảng trắng thành một danh sách gồm từng địa chỉ IP riêng lẻ.

### 4. Duyệt qua danh sách cần xóa
```python
for element in remove_list:
```
Thiết lập vòng lặp `for` với biến lặp `element` để lần lượt duyệt qua từng địa chỉ IP trong `remove_list`.

### 5. Xóa các địa chỉ IP nằm trong danh sách cần xóa
```python
    if element in ip_addresses:
        ip_addresses.remove(element)
```
Kiểm tra điều kiện tồn tại bằng `if element in ip_addresses:` và xóa các IP trùng khớp bằng `.remove(element)`. Cách dùng `.remove()` này khả thi vì `ip_addresses` không chứa địa chỉ IP trùng lặp.

### 6. Cập nhật tệp với danh sách IP mới
```python
ip_addresses = "\n".join(ip_addresses)

with open(import_file, "w") as file:
    file.write(ip_addresses)
```
Chuyển danh sách đã cập nhật ngược lại thành chuỗi phân cách bằng dấu xuống dòng qua `"\n".join(ip_addresses)`, sau đó mở `import_file` ở chế độ ghi (`"w"`) và gọi `file.write(ip_addresses)` để ghi đè nội dung mới vào tệp gốc.

## Tóm tắt Thuật toán (Summary)
Thuật toán dùng `with open()` và `.read()` để đọc tệp thành chuỗi, chuyển sang danh sách bằng `.split()`, duyệt qua `remove_list` bằng vòng lặp `for`, kiểm tra bằng câu lệnh `if` và xóa IP trùng khớp qua `.remove()` (khả thi vì `ip_addresses` không chứa IP trùng lặp). Cuối cùng, ghép danh sách lại bằng `"\n".join()` và ghi đè lại tệp gốc ở chế độ `"w"` với `.write()`.
