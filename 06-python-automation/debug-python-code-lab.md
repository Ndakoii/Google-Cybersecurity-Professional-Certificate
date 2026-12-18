# Debug Python Code: Fix Syntax, Runtime, and Logic Errors
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 4: Python in Practice)
- **Date:** December 18, 2026
- **Tools Used:** Python 3, Jupyter Notebook, Syntax and Exception Debugging, Indentation, List Indexing, File I/O
- **Focus Areas:** Debugging Python Syntax, Resolving Runtime Exceptions, Correcting Security Logic
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Completed seven debugging tasks involving syntax errors, runtime exceptions, and logic errors. Corrected missing punctuation, invalid assignment in a conditional, indentation, a misspelled list variable, an out-of-range index, a malformed `with` statement, a reversed `.split()` call, and incorrect operating-system patch schedule indexes. The fixed examples run as executable Python and illustrate how error messages and output checks help locate defects.

## Debugging Tasks & Corrected Code

### Task 1: Add the missing colon to a `for` loop
**Problem:** A `for` loop header without a colon raises `SyntaxError`.

```python
usernames_list = ["elarson", "bmoreno", "sgilmore"]

for username in usernames_list:
    print(username)
```

### Task 2: Close the string and separate list items with a comma
**Problem:** A missing closing quote and comma makes the list invalid Python and raises `SyntaxError`.

```python
usernames_list = ["elarson", "bmoreno", "sgilmore"]
print(usernames_list)
```

### Task 3: Add the missing closing parenthesis
**Problem:** An unmatched parenthesis in a `print()` call raises `SyntaxError`.

```python
print("update needed".upper())
```

### Task 4: Correct comparison, indentation, and the variable name
**Problems:** `=` cannot be used as a comparison in an `if` statement (`SyntaxError`); a misindented `print()` raises `IndentationError`; referring to `username_list` instead of the defined `usernames_list` raises `NameError`.

```python
usernames_list = ["elarson", "bmoreno", "sgilmore"]
username = "bmoreno"

if username == "bmoreno":
    print("Approved user:", username)
    if username in usernames_list:
        print("Username found in the approved list.")
```

### Task 5: Use an in-range list index
**Problem:** A list with five items has indexes 0 through 4. Accessing index 5 raises `IndexError`.

```python
usernames_list = ["elarson", "bmoreno", "sgilmore", "eraab", "gesparza"]
print(usernames_list[4])
```

### Task 6: Fix the `with` statement and call `.split()` on the string
**Problems:** The `with` header needs a colon (`SyntaxError`). `split.ip_addresses()` tries to use `split` as an object and raises `NameError`; call `.split()` on `ip_addresses` instead.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as temporary_directory:
    import_file = Path(temporary_directory) / "allow_list.txt"
    import_file.write_text("192.168.1.10 192.168.1.11", encoding="utf-8")

    with open(import_file, "r", encoding="utf-8") as file:
        ip_addresses = file.read()

    ip_addresses = ip_addresses.split()
    print(ip_addresses)
```

### Task 7: Correct the patch-schedule indexes
**Problem:** The list stores `"OS 1"` at index 0 and `"OS 2"` at index 1. Using the opposite indexes is a logic error: the program runs, but associates the wrong patch instructions with each operating system.

```python
patch_schedule = ["OS 1: update needed", "OS 2: no update needed"]
print(patch_schedule[0])  # OS 1
print(patch_schedule[1])  # OS 2
```

## Error Type Comparison

| Error type | What it means | Example from the tasks | How to resolve it |
| :--- | :--- | :--- | :--- |
| **Syntax error** | Python cannot parse the code. | Missing `:` or quote; `=` used in an `if` comparison. | Fix punctuation and use valid Python syntax, such as `==` for comparison. |
| **Exception (runtime error)** | Code parses, but execution raises an error. | `usernames_list[5]` raises `IndexError`; undefined `username_list` raises `NameError`. | Read the traceback, verify names and values, and use a valid index. |
| **Logic error** | Code runs but produces an incorrect result. | Reversed indexes associate the wrong patch instruction with an OS. | Check the data order and verify each output against the intended result. |

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Gỡ lỗi Python: Sửa lỗi Cú pháp, Lỗi Khi chạy và Lỗi Logic
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 4: Thực hành Python)
- **Ngày thực hiện:** 18/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Gỡ lỗi cú pháp và ngoại lệ, Thụt lề, Đánh chỉ mục danh sách, Thao tác tệp
- **Trọng tâm:** Gỡ lỗi cú pháp Python, Xử lý ngoại lệ khi chạy, Sửa logic bảo mật
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Hoàn thành bảy tác vụ gỡ lỗi liên quan đến lỗi cú pháp, ngoại lệ khi chạy và lỗi logic. Đã sửa dấu câu bị thiếu, phép gán sai trong điều kiện, thụt lề, tên biến danh sách bị viết sai, chỉ mục ngoài phạm vi, câu lệnh `with` sai cú pháp, lời gọi `.split()` đảo ngược và chỉ mục lịch vá hệ điều hành không chính xác. Các ví dụ đã sửa có thể chạy được và minh họa cách dùng thông báo lỗi cũng như kiểm tra đầu ra để tìm lỗi.

## Các Tác vụ Gỡ lỗi & Mã đã Sửa

### Tác vụ 1: Thêm dấu hai chấm còn thiếu vào vòng lặp `for`
**Vấn đề:** Phần đầu vòng lặp `for` thiếu dấu hai chấm sẽ gây `SyntaxError`.

```python
usernames_list = ["elarson", "bmoreno", "sgilmore"]

for username in usernames_list:
    print(username)
```

### Tác vụ 2: Đóng chuỗi và thêm dấu phẩy giữa các phần tử danh sách
**Vấn đề:** Thiếu dấu ngoặc kép đóng và dấu phẩy khiến danh sách không phải cú pháp Python hợp lệ, gây `SyntaxError`.

```python
usernames_list = ["elarson", "bmoreno", "sgilmore"]
print(usernames_list)
```

### Tác vụ 3: Thêm dấu ngoặc đơn đóng còn thiếu
**Vấn đề:** Dấu ngoặc đơn không được đóng trong lệnh `print()` sẽ gây `SyntaxError`.

```python
print("update needed".upper())
```

### Tác vụ 4: Sửa phép so sánh, thụt lề và tên biến
**Vấn đề:** Không thể dùng `=` làm phép so sánh trong điều kiện `if` (`SyntaxError`); `print()` sai thụt lề gây `IndentationError`; dùng `username_list` thay cho biến đã khai báo `usernames_list` gây `NameError`.

```python
usernames_list = ["elarson", "bmoreno", "sgilmore"]
username = "bmoreno"

if username == "bmoreno":
    print("Approved user:", username)
    if username in usernames_list:
        print("Username found in the approved list.")
```

### Tác vụ 5: Dùng chỉ mục nằm trong phạm vi danh sách
**Vấn đề:** Danh sách có năm phần tử dùng các chỉ mục từ 0 đến 4. Truy cập chỉ mục 5 sẽ gây `IndexError`.

```python
usernames_list = ["elarson", "bmoreno", "sgilmore", "eraab", "gesparza"]
print(usernames_list[4])
```

### Tác vụ 6: Sửa câu lệnh `with` và gọi `.split()` trên chuỗi
**Vấn đề:** Phần đầu câu lệnh `with` cần có dấu hai chấm (`SyntaxError`). `split.ip_addresses()` xem `split` như một đối tượng và gây `NameError`; hãy gọi `.split()` trên `ip_addresses`.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as temporary_directory:
    import_file = Path(temporary_directory) / "allow_list.txt"
    import_file.write_text("192.168.1.10 192.168.1.11", encoding="utf-8")

    with open(import_file, "r", encoding="utf-8") as file:
        ip_addresses = file.read()

    ip_addresses = ip_addresses.split()
    print(ip_addresses)
```

### Tác vụ 7: Sửa chỉ mục trong lịch vá
**Vấn đề:** Danh sách lưu `"OS 1"` ở chỉ mục 0 và `"OS 2"` ở chỉ mục 1. Dùng ngược chỉ mục là lỗi logic: chương trình vẫn chạy nhưng gắn hướng dẫn vá sai với từng hệ điều hành.

```python
patch_schedule = ["OS 1: update needed", "OS 2: no update needed"]
print(patch_schedule[0])  # OS 1
print(patch_schedule[1])  # OS 2
```

## So sánh Các Loại Lỗi

| Loại lỗi | Ý nghĩa | Ví dụ trong các tác vụ | Cách khắc phục |
| :--- | :--- | :--- | :--- |
| **Lỗi cú pháp** | Python không thể phân tích mã nguồn. | Thiếu `:` hoặc dấu ngoặc kép; dùng `=` để so sánh trong `if`. | Sửa dấu câu và dùng cú pháp hợp lệ, chẳng hạn `==` để so sánh. |
| **Ngoại lệ (lỗi khi chạy)** | Mã phân tích được nhưng phát sinh lỗi khi thực thi. | `usernames_list[5]` gây `IndexError`; `username_list` chưa khai báo gây `NameError`. | Đọc traceback, kiểm tra tên biến và giá trị, dùng chỉ mục hợp lệ. |
| **Lỗi logic** | Chương trình chạy nhưng cho kết quả không chính xác. | Đảo chỉ mục làm gắn sai hướng dẫn vá với hệ điều hành. | Kiểm tra thứ tự dữ liệu và đối chiếu đầu ra với kết quả mong muốn. |
