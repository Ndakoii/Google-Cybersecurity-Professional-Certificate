# Regular Expressions for Device ID Extraction & IP Log Triage
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 4: Python in Practice)
- **Date:** December 17, 2026
- **Tools Used:** Python 3, Jupyter Notebook, `re` Module (`re.findall()`), Quantifiers (`+`, `{1,3}`), Loops & Conditionals
- **Focus Areas:** Outdated Device Identification (`r15\w+`), Valid IPv4 Extraction, Flagged IP Incident Triage
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Used Python's `re` module and `re.findall()` to extract security-relevant patterns from raw text logs. Isolated device IDs beginning with `"r15"` (indicating devices needing OS updates) using `r15\w+`, iteratively refined an IP extraction regex from `\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d` to `\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}`, and cross-referenced extracted IP addresses against a `flagged_addresses` watchlist.

## Python Code Implementation
```python
import re

# Part 1: Extract Device IDs Starting with "r15"
devices = "r262c36 67bv8fy 41j1u2e r151dm4 1270t3o 42dr56i r15xk9h 2j33krk 253be78 ac742a1 r15u9q5 zh86b2l ii286fq 9x482kt 6oa6m6u x3463ac i4l56nq g07h55q 081qc9t r159r1u"
target_pattern = r"r15\w+"
print(re.findall(target_pattern, devices))

# Part 2: Extract Valid IP Addresses & Compare Against Flagged List
log_file = (
    "eraab 2022-05-10 6:03:41 192.168.152.148 \n"
    "iuduike 2022-05-09 6:46:40 192.168.22.115 \n"
    "smartell 2022-05-09 19:30:32 192.168.190.178 \n"
    "arutley 2022-05-12 17:00:59 1923.1689.3.24 \n"
    "rjensen 2022-05-11 0:59:26 192.168.213.128 \n"
    "aestrada 2022-05-09 19:28:12 1924.1680.27.57 \n"
    "asundara 2022-05-11 18:38:07 192.168.96.200 \n"
    "dkot 2022-05-12 10:52:00 1921.168.1283.75 \n"
    "abernard 2022-05-12 23:38:46 19245.168.2345.49 \n"
    "cjackson 2022-05-12 19:36:42 192.168.247.153 \n"
    "jclark 2022-05-10 10:48:02 192.168.174.117 \n"
    "alevitsk 2022-05-08 12:09:10 192.16874.1390.176 \n"
    "jrafael 2022-05-10 22:40:01 192.168.148.115 \n"
    "yappiah 2022-05-12 10:37:22 192.168.103.10654 \n"
    "daquino 2022-05-08 7:02:35 192.168.168.144"
)

pattern = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"
valid_ip_addresses = re.findall(pattern, log_file)
flagged_addresses = ["192.168.190.178", "192.168.96.200", "192.168.174.117", "192.168.168.144"]

for address in valid_ip_addresses:
    if address in flagged_addresses:
        print("The IP address", address, "has been flagged for further analysis.")
    else:
        print("The IP address", address, "does not require further analysis.")
```

## Regex Refinement & Results

| Pattern | Behavior | Trade-off |
| :--- | :--- | :--- |
| **`r15\w+`** | Matches device IDs starting with `r15` | Captures all 4 outdated devices (`r151dm4`, `r15xk9h`, `r15u9q5`, `r159r1u`) |
| **`\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d`** | Matches exact 3-digit octets | Misses valid 2-digit octets (`192.168.22.115`, `192.168.96.200`) |
| **`\d+\.\d+\.\d+\.\d+`** | Matches 1+ digits per octet | Includes invalid 4–5 digit octets (`1923.1689.3.24`) |
| **`\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}`** | Matches 1–3 digits per octet | Accurately isolates valid IP shapes for watchlist triage |

The specified quantifier pattern teaches octet-width matching. For dependable extraction from arbitrary text, the notebook and script also use digit/dot boundaries to avoid matching a valid-looking substring inside a malformed longer address. A production validator should additionally check that each octet is between 0 and 255 (for example, with Python's `ipaddress` module).

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Biểu thức Chính quy (Regex) cho Trích xuất Mã Thiết bị & Phân loại IP Nhật ký
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 4: Thực hành Python)
- **Ngày thực hiện:** 17/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Mô-đun `re` (`re.findall()`), Ký hiệu lượng từ (`+`, `{1,3}`), Vòng lặp & Điều kiện
- **Trọng tâm:** Nhận diện thiết bị cũ (`r15\w+`), Trích xuất IPv4 hợp lệ, Đối chiếu danh sách IP bị gắn cờ
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Sử dụng mô-đun `re` và hàm `re.findall()` trong Python để trích xuất các mẫu dữ liệu bảo mật từ nhật ký văn bản thô. Cô lập các mã thiết bị bắt đầu bằng `"r15"` (cần cập nhật hệ điều hành) bằng biểu thức `r15\w+`, tinh chỉnh biểu thức trích xuất IP từ `\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d` sang `\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}`, và đối chiếu danh sách IP hợp lệ với `flagged_addresses`.

## So sánh Quá trình Tinh chỉnh Regex

| Biểu thức | Hành vi | Nhận xét |
| :--- | :--- | :--- |
| **`r15\w+`** | Khớp mã thiết bị bắt đầu bằng `r15` | Lấy đủ 4 thiết bị cũ (`r151dm4`, `r15xk9h`, `r15u9q5`, `r159r1u`) |
| **`\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d`** | Khớp đúng 3 chữ số mỗi octet | Bỏ sót IP hợp lệ có 2 chữ số (`192.168.22.115`, `192.168.96.200`) |
| **`\d+\.\d+\.\d+\.\d+`** | Khớp từ 1 chữ số trở lên mỗi octet | Bắt cả IP sai định dạng 4–5 chữ số (`1923.1689.3.24`) |
| **`\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}`** | Khớp 1–3 chữ số mỗi octet | Cô lập chính xác định dạng IP để đối chiếu cảnh báo |

Mẫu lượng từ trên minh họa việc giới hạn độ dài octet. Khi trích xuất từ văn bản bất kỳ, notebook và script còn dùng ranh giới chữ số/dấu chấm để tránh khớp một phần địa chỉ sai định dạng dài hơn. Công cụ xác thực dùng trong môi trường thực tế cũng cần kiểm tra mỗi octet nằm trong khoảng 0–255 (ví dụ bằng mô-đun `ipaddress` của Python).
