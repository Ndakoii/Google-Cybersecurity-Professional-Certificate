# Create Conditional Statements for OS Patching & Access Control
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 2: Write Effective Python Code)
- **Date:** December 16, 2026
- **Tools Used:** Python 3, Jupyter Notebook, Conditional Statements (`if`/`elif`/`else`), Logical & Membership Operators (`and`, `or`, `in`)
- **Focus Areas:** Automated OS Update Triage, Allow-List Membership Validation, Organization-Hours Login Verification
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Built and refined Python conditional workflows to automate two core security analyst checks: identifying endpoints requiring operating system updates and validating user login attempts against both an approved username allow list and authorized organization hours. Consolidated multi-branch conditions using `elif`, membership (`in`), and logical (`or`, `and`) operators for cleaner, maintainable security logic.

## Python Code Implementation
```python
# Part 1: Automated Operating System Update Triage
system = "OS 3"

if system == "OS 2":
    print("no update needed")
elif system == "OS 1" or system == "OS 3":
    print("update needed")

# Part 2: Combined Allow-List & Organization-Hours Login Validation
approved_list = ["elarson", "bmoreno", "tshah", "sgilmore", "eraab"]
username = "bmoreno"
organization_hours = True

if username in approved_list and organization_hours == True:
    print("Login attempt made by an approved user during organization hours.")
else:
    print("Username not approved or login attempt made outside of organization hours.")
```

## Conditional Logic & Security Decision Matrix

| Security Check | Python Condition / Operator | `True` Outcome | `False` Outcome |
| :--- | :--- | :--- | :--- |
| **OS Up-to-Date Check** | `system == "OS 2"` | Prints `"no update needed"` | Proceeds to `elif` check |
| **Outdated OS Check** | `elif system == "OS 1" or system == "OS 3"` | Prints `"update needed"` | Ignores unrecognized OS values |
| **Allow-List Membership** | `username in approved_list` | User is authorized on device | User denied device access |
| **Combined Login Policy** | `username in approved_list and organization_hours == True` | Grants valid login confirmation | Flags unapproved user or off-hours attempt |

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Xây dựng Câu lệnh Điều kiện cho Kiểm tra Bản vá Hệ điều hành & Kiểm soát Truy cập
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 2: Viết mã Python Hiệu quả)
- **Ngày thực hiện:** 16/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Câu lệnh điều kiện (`if`/`elif`/`else`), Toán tử logic & thành viên (`and`, `or`, `in`)
- **Trọng tâm:** Phân loại cập nhật hệ điều hành tự động, Xác thực danh sách cho phép (Allow List), Kiểm tra khung giờ làm việc
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Xây dựng và tối ưu hóa các luồng xử lý điều kiện bằng Python nhằm tự động hóa hai tác vụ kiểm tra cốt lõi của chuyên viên bảo mật: xác định thiết bị đầu cuối cần cập nhật hệ điều hành và xác thực lượt đăng nhập dựa trên danh sách tài khoản được cấp quyền cùng khung giờ làm việc hợp lệ. Sử dụng `elif`, toán tử thành viên (`in`) và toán tử logic (`or`, `and`) để mã nguồn ngắn gọn, dễ bảo trì.

## Mã Nguồn Python Thực thi
```python
# Phần 1: Phân loại tự động trạng thái cập nhật hệ điều hành
system = "OS 3"

if system == "OS 2":
    print("no update needed")
elif system == "OS 1" or system == "OS 3":
    print("update needed")

# Phần 2: Kiểm tra kết hợp danh sách cho phép & khung giờ làm việc
approved_list = ["elarson", "bmoreno", "tshah", "sgilmore", "eraab"]
username = "bmoreno"
organization_hours = True

if username in approved_list and organization_hours == True:
    print("Login attempt made by an approved user during organization hours.")
else:
    print("Username not approved or login attempt made outside of organization hours.")
```

## Ma trận Logic Điều kiện & Quyết định Bảo mật

| Kiểm tra Bảo mật | Biểu thức Điều kiện / Toán tử | Kết quả khi `True` | Kết quả khi `False` |
| :--- | :--- | :--- | :--- |
| **Hệ điều hành mới nhất** | `system == "OS 2"` | In `"no update needed"` | Chuyển sang nhánh `elif` |
| **Hệ điều hành cần cập nhật** | `elif system == "OS 1" or system == "OS 3"` | In `"update needed"` | Bỏ qua chuỗi OS không xác định |
| **Kiểm tra Allow List** | `username in approved_list` | Người dùng được phép truy cập thiết bị | Từ chối quyền truy cập thiết bị |
| **Chính sách đăng nhập kết hợp** | `username in approved_list and organization_hours == True` | Xác nhận đăng nhập hợp lệ trong giờ làm việc | Cảnh báo tài khoản trái phép hoặc ngoài giờ |
