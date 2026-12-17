# Create Parameterized Functions & Built-In Analysis for Login Anomaly Detection
- **Course:** Course 7 — Automate Cybersecurity Tasks with Python (Module 3: Work with Strings and Lists)
- **Date:** December 17, 2026
- **Tools Used:** Python 3, Jupyter Notebook, Built-in Functions (`sorted()`, `max()`), User-Defined Functions (`def`), Parameters & `return`, Conditionals (`if`)
- **Focus Areas:** Monthly Failed-Login Outlier Detection, Dynamic Login-Ratio Analysis, Automated Anomaly Alerting
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Combined Python's built-in functions (`sorted()`, `max()`) with a parameterized user-defined function (`analyze_logins()`) to automate login anomaly detection. Identified November (`264`) and December (`223`) as high-volume failed-login outliers from monthly telemetry, then built a reusable function that calculates and returns a user's daily login ratio (`login_ratio`) to trigger automated threshold alerts (`>= 3`).

## Python Code Implementation
```python
# Part 1: Built-in Outlier Detection on Monthly Failed Logins
failed_login_list = [119, 101, 99, 91, 92, 105, 108, 85, 88, 90, 264, 223]
print(sorted(failed_login_list))
print(max(failed_login_list))

# Part 2: Parameterized Login Ratio Function with Return Value & Alert
def analyze_logins(username, current_day_logins, average_day_logins):
    print("Current day login total for", username, "is", current_day_logins)
    print("Average logins per day for", username, "is", average_day_logins)
    login_ratio = current_day_logins / average_day_logins
    return login_ratio

login_analysis = analyze_logins("ejones", 9, 3)

if login_analysis >= 3:
    print("Alert! This account has more login activity than normal.")
```

## Function Components & Security Findings

| Component | Type | Result / Security Insight |
| :--- | :--- | :--- |
| **`sorted(failed_login_list)`** | Built-in function | Orders monthly counts `[85, ..., 119, 223, 264]`, highlighting late-year spikes. |
| **`max(failed_login_list)`** | Built-in function | Isolates peak failed-login count **`264`** (November) for priority triage. |
| **`analyze_logins(u, c, a)`** | User-defined (`return`) | Computes and returns `login_ratio = c / a` (`3.0` for `"ejones"`). |
| **`if login_analysis >= 3:`** | Conditional alert | Triggers `"Alert! This account has more login activity than normal."` |

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Xây dựng Hàm có Tham số & Hàm Có sẵn để Phát hiện Bất thường Đăng nhập
- **Khóa học:** Course 7 — Tự động hóa Tác vụ An ninh mạng với Python (Module 3: Làm việc với Chuỗi và Danh sách)
- **Ngày thực hiện:** 17/12/2026
- **Công cụ sử dụng:** Python 3, Jupyter Notebook, Hàm có sẵn (`sorted()`, `max()`), Hàm tự định nghĩa (`def`), Tham số & `return`, Câu lệnh điều kiện (`if`)
- **Trọng tâm:** Phát hiện ngoại lệ đăng nhập thất bại theo tháng, Phân tích tỷ lệ đăng nhập động, Cảnh báo bất thường tự động
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Kết hợp các hàm có sẵn của Python (`sorted()`, `max()`) với hàm tự định nghĩa có tham số (`analyze_logins()`) để tự động hóa việc phát hiện bất thường đăng nhập. Xác định tháng 11 (`264`) và tháng 12 (`223`) là các điểm ngoại lệ tăng đột biến về số lần đăng nhập thất bại, đồng thời xây dựng hàm tính toán và trả về tỷ lệ đăng nhập trong ngày (`login_ratio`) nhằm kích hoạt cảnh báo tự động khi vượt ngưỡng (`>= 3`).

## Mã Nguồn Python Thực thi
```python
# Phần 1: Phát hiện ngoại lệ bằng hàm có sẵn trên dữ liệu đăng nhập thất bại
failed_login_list = [119, 101, 99, 91, 92, 105, 108, 85, 88, 90, 264, 223]
print(sorted(failed_login_list))
print(max(failed_login_list))

# Phần 2: Hàm phân tích tỷ lệ đăng nhập có trả về giá trị & cảnh báo
def analyze_logins(username, current_day_logins, average_day_logins):
    print("Current day login total for", username, "is", current_day_logins)
    print("Average logins per day for", username, "is", average_day_logins)
    login_ratio = current_day_logins / average_day_logins
    return login_ratio

login_analysis = analyze_logins("ejones", 9, 3)

if login_analysis >= 3:
    print("Alert! This account has more login activity than normal.")
```

## Thành phần Hàm & Kết quả Bảo mật

| Thành phần | Loại | Kết quả / Nhận định Bảo mật |
| :--- | :--- | :--- |
| **`sorted(failed_login_list)`** | Hàm có sẵn | Sắp xếp số liệu theo tháng `[85, ..., 119, 223, 264]`, làm rõ đột biến cuối năm. |
| **`max(failed_login_list)`** | Hàm có sẵn | Cô lập mức đăng nhập thất bại cao nhất **`264`** (tháng 11) để ưu tiên điều tra. |
| **`analyze_logins(u, c, a)`** | Hàm tự định nghĩa (`return`) | Tính và trả về `login_ratio = c / a` (`3.0` cho `"ejones"`). |
| **`if login_analysis >= 3:`** | Điều kiện cảnh báo | Kích hoạt `"Alert! This account has more login activity than normal."` |
