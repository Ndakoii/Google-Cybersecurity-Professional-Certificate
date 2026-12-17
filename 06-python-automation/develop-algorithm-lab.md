# Develop a User & Device Verification Algorithm in Python
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 4: Python in Practice)
- **Date:** December 17, 2026
- **Tools Used:** Python 3, Jupyter Notebook, Synchronized Lists (`.append()`, `.remove()`, `.index()`), Nested Conditionals, User-Defined Functions (`def`)
- **Focus Areas:** Access Control Verification, Synchronized Asset Mapping, Automated Multi-Step Login Algorithm
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Designed and implemented a Python algorithm (`login(username, device_id)`) that automates verifying whether a user is approved to access a system and whether the device they presented matches their assigned device ID. Used synchronized lists updated via `.append()` and `.remove()`, cross-referenced entries with `.index()`, and structured multi-step verification using nested conditionals inside a reusable function.

## Python Code Implementation
```python
approved_users = ["elarson", "bmoreno", "sgilmore", "eraab", "gesparza"]
approved_devices = ["8rp2k75", "hl0s5o1", "4n482ts", "a307vir", "3rcv4w6"]

def login(username, device_id):
    if username in approved_users:
        print("The user", username, "is approved to access the system.")
        ind = approved_users.index(username)

        if device_id == approved_devices[ind]:
            print(device_id, "is the assigned device for", username)
        else:
            print(device_id, "is not their assigned device.")
    else:
        print("The username", username, "is not approved to access the system.")

login("sgilmore", "4n482ts")
login("sgilmore", "9999999")
login("unknown", "4n482ts")
```

## Algorithm Decision Flow

| Case | Username Approved? | Device Matches Assigned Index? | Output |
| :--- | :--- | :--- | :--- |
| **Valid Login** | Yes (`in approved_users`) | Yes (`device_id == approved_devices[ind]`) | Approves user & confirms assigned device |
| **Wrong Device** | Yes (`in approved_users`) | No (`!= approved_devices[ind]`) | Approves user & flags unassigned device |
| **Unapproved User** | No | Skipped | Denies system access for username |

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Xây dựng Thuật toán Xác thực Người dùng & Thiết bị bằng Python
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 4: Thực hành Python)
- **Ngày thực hiện:** 17/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Danh sách đồng bộ (`.append()`, `.remove()`, `.index()`), Điều kiện lồng nhau, Hàm tự định nghĩa (`def`)
- **Trọng tâm:** Xác thực kiểm soát truy cập, Ánh xạ tài sản đồng bộ, Thuật toán đăng nhập nhiều bước
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Thiết kế và triển khai thuật toán Python (`login(username, device_id)`) nhằm tự động hóa việc kiểm tra xem người dùng có được cấp quyền truy cập hệ thống hay không và thiết bị họ mang theo có khớp với mã thiết bị được giao hay không. Sử dụng hai danh sách đồng bộ cập nhật qua `.append()` / `.remove()`, tra cứu chéo bằng `.index()` và tổ chức kiểm tra nhiều bước bằng câu lệnh điều kiện lồng nhau.

## Mã Nguồn Python Thực thi
```python
approved_users = ["elarson", "bmoreno", "sgilmore", "eraab", "gesparza"]
approved_devices = ["8rp2k75", "hl0s5o1", "4n482ts", "a307vir", "3rcv4w6"]

def login(username, device_id):
    if username in approved_users:
        print("The user", username, "is approved to access the system.")
        ind = approved_users.index(username)

        if device_id == approved_devices[ind]:
            print(device_id, "is the assigned device for", username)
        else:
            print(device_id, "is not their assigned device.")
    else:
        print("The username", username, "is not approved to access the system.")

login("sgilmore", "4n482ts")
login("sgilmore", "9999999")
login("unknown", "4n482ts")
```

## Luồng Quyết định của Thuật toán

| Trường hợp | Tài khoản hợp lệ? | Thiết bị khớp chỉ mục? | Kết quả đầu ra |
| :--- | :--- | :--- | :--- |
| **Đăng nhập hợp lệ** | Có (`in approved_users`) | Có (`== approved_devices[ind]`) | Chấp nhận người dùng & xác nhận đúng thiết bị |
| **Sai thiết bị** | Có (`in approved_users`) | Không (`!= approved_devices[ind]`) | Chấp nhận người dùng & cảnh báo sai thiết bị |
| **Tài khoản trái phép** | Không | Bỏ qua | Từ chối quyền truy cập hệ thống |
