# Automated IP Allow-List Update Algorithm in Python
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 4: Python in Practice)
- **Date:** December 18, 2026
- **Tools Used:** Python 3, Jupyter Notebook, File I/O (`with open()`, `.read()`, `.write()`), `.split()`, `.join()`, `.remove()`, Functions (`def`)
- **Focus Areas:** Access Control Automation, IP Allow-List Management, File Parsing & Rewriting
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Developed a reusable Python function `update_file(import_file, remove_list)` to automate revoking IP addresses from an organization's `allow_list.txt`. The algorithm ingests the file as a string, converts it to a list with `.split()`, removes unauthorized IPs using a `for` loop and `if` membership check against `remove_list`, reconstructs the string with `" ".join()`, and overwrites the file using `"w"` mode. Iterating over a copy while removing entries ensures consecutive revoked IP addresses are all removed.

## Python Code Implementation
```python
def update_file(import_file, remove_list):
    with open(import_file, "r") as file:
        ip_addresses = file.read()

    ip_addresses = ip_addresses.split()

    # Iterate over a copy so adjacent revoked entries are not skipped.
    for element in ip_addresses.copy():
        if element in remove_list:
            ip_addresses.remove(element)

    ip_addresses = " ".join(ip_addresses)

    with open(import_file, "w") as file:
        file.write(ip_addresses)

# Example call
update_file("allow_list.txt", ["192.168.25.60", "192.168.140.81", "192.168.203.198"])

with open("allow_list.txt", "r") as file:
    print(file.read())
```

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Thuật toán Tự động Cập nhật Danh sách IP Được phép bằng Python
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 4: Thực hành Python)
- **Ngày thực hiện:** 18/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Thao tác tệp (`with open()`, `.read()`, `.write()`), `.split()`, `.join()`, `.remove()`, Hàm (`def`)
- **Trọng tâm:** Tự động hóa kiểm soát truy cập, Quản lý tệp `allow_list.txt`, Phân tích & ghi đè tệp
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Xây dựng hàm Python tái sử dụng `update_file(import_file, remove_list)` nhằm tự động thu hồi quyền truy cập của các địa chỉ IP nằm trong `remove_list` khỏi tệp `allow_list.txt`. Thuật toán đọc nội dung tệp thành chuỗi, tách thành danh sách bằng `.split()`, xóa các IP bị thu hồi bằng vòng lặp `for` kết hợp điều kiện `if`, ghép lại thành chuỗi qua `" ".join()` và ghi đè lại tệp ở chế độ `"w"`. Vòng lặp trên bản sao danh sách giúp xóa đầy đủ các địa chỉ cần thu hồi nằm liền kề nhau.
