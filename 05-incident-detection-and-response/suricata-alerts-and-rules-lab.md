# Examining Alerts, Logs, and Custom Rules with Suricata IDS
- **Course:** Course 6 — Sound the Alarm: Detection and Response (Module 4: Security Information and Event Management)
- **Date:** December 13, 2026
- **Tools Used:** Suricata IDS/IPS, `jq` JSON Processor, Linux Bash CLI
- **Focus Areas:** Intrusion Detection Signatures, Suricata Rule Anatomy, PCAP Replay Testing, `fast.log` vs. `eve.json` Telemetry Analysis
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Configured and executed **Suricata**, an open-source Intrusion Detection and Prevention System (IDS/IPS), against a captured network traffic dataset (`sample.pcap`) using custom signature definitions (`custom.rules`). Analyzed rule anatomy across action, header, and option fields, verified alert generation in `/var/log/suricata/fast.log`, and queried structured JSON telemetry in `/var/log/suricata/eve.json` using `jq` to correlate network flows via `flow_id`.

## Suricata Custom Rule Anatomy
Inspected the signature in `/home/analyst/custom.rules`:
```suricata
alert http $HOME_NET any -> $EXTERNAL_NET any (msg:"GET on wire"; flow:established,to_server; content:"GET"; http_method; sid:12345; rev:3;)
```

| Rule Component | Syntax Element | Functional Purpose |
| :--- | :--- | :--- |
| **Action** | `alert` | Generates an alert when traffic matches all signature conditions (other actions: `drop`, `pass`, `reject`). |
| **Header** | `http $HOME_NET any -> $EXTERNAL_NET any` | Monitors outbound HTTP traffic from any port in `$HOME_NET` (`172.21.224.0/20`) to any port in `$EXTERNAL_NET`. |
| **Options** | `msg:"GET on wire"; flow:established,to_server; content:"GET"; http_method; sid:12345; rev:3;` | Matches established client-to-server HTTP `GET` requests, logs alert text `"GET on wire"`, and tracks signature ID `12345` (revision `3`). |

## Commands Executed & Telemetry Analysis

| Step / Objective | Command Executed | Key Output & Findings |
| :--- | :--- | :--- |
| **1. Replay PCAP with Custom Rules** | `sudo suricata -r sample.pcap -S custom.rules -k none` | Processed `sample.pcap` using `custom.rules` while disabling checksum validation (`-k none`) for offline replay. |
| **2. Quick Alert Verification (`fast.log`)** | `cat /var/log/suricata/fast.log` | Confirmed two triggered `[1:12345:3] GET on wire` TCP alerts from `172.21.224.2` to external HTTP servers (`142.250.1.139:80`). |
| **3. Structured Log Extraction (`eve.json`)** | `jq -c "[.timestamp,.flow_id,.alert.signature,.proto,.dest_ip]" /var/log/suricata/eve.json` | Extracted structured JSON fields showing `severity: 3`, signature `"GET on wire"`, and destination IPs `142.250.1.139` and `142.250.1.102`. |
| **4. Network Flow Correlation** | `jq "select(.flow_id==14500150016149)" /var/log/suricata/eve.json` | Correlated all alerts, HTTP metadata, and flow records sharing the same 16-digit `flow_id` session identifier. |

## Security Analyst Takeaways
- **`fast.log` vs. `eve.json`:** While `fast.log` provides a quick, single-line summary useful for rule QA testing, it is deprecated for full incident response. **`eve.json`** is the modern SIEM-ready standard because its structured JSON schema preserves rich metadata (`flow_id`, HTTP headers, TLS details, payload context) needed for automated ingestion and threat hunting.
- **Flow Correlation with `flow_id`:** Querying `eve.json` by `flow_id` enables analysts to pivot seamlessly from an IDS alert to the underlying connection state and application-layer telemetry of the exact same network session.

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Kiểm tra Cảnh báo, Nhật ký và Quy tắc Tùy chỉnh với Suricata IDS
- **Khóa học:** Course 6 — Sound the Alarm: Detection and Response (Module 4: Quản lý Thông tin và Sự kiện Bảo mật - SIEM)
- **Ngày thực hiện:** 13/12/2026
- **Công cụ sử dụng:** Suricata IDS/IPS, Trình xử lý JSON `jq`, Giao diện dòng lệnh Linux Bash
- **Trọng tâm:** Chữ ký phát hiện xâm nhập, Cấu trúc quy tắc Suricata, Kiểm thử phát lại PCAP, Phân tích nhật ký `fast.log` và `eve.json`
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Cấu hình và vận hành **Suricata**, hệ thống phát hiện và ngăn chặn xâm nhập mã nguồn mở (IDS/IPS), trên tập dữ liệu lưu lượng mạng mẫu (`sample.pcap`) kết hợp tệp quy tắc tùy chỉnh (`custom.rules`). Phân tích cấu trúc quy tắc gồm hành động (action), tiêu đề (header) và tùy chọn (options); xác minh cảnh báo xuất ra trong tệp `/var/log/suricata/fast.log` và truy vấn dữ liệu đo lường JSON chi tiết trong `/var/log/suricata/eve.json` bằng công cụ `jq` thông qua mã phiên `flow_id`.

## Cấu trúc Quy tắc Tùy chỉnh trong Suricata
Kiểm tra chữ ký trong tệp `/home/analyst/custom.rules`:
```suricata
alert http $HOME_NET any -> $EXTERNAL_NET any (msg:"GET on wire"; flow:established,to_server; content:"GET"; http_method; sid:12345; rev:3;)
```

| Thành phần Quy tắc | Cú pháp | Chức năng Kỹ thuật |
| :--- | :--- | :--- |
| **Hành động (Action)** | `alert` | Tạo cảnh báo khi gói tin khớp toàn bộ điều kiện (các hành động khác: `drop`, `pass`, `reject`). |
| **Tiêu đề (Header)** | `http $HOME_NET any ->$EXTERNAL_NET any` | Giám sát lưu lượng HTTP đi ra từ mọi cổng thuộc mạng nội bộ `$HOME_NET` (`172.21.224.0/20`) tới mạng ngoài `$EXTERNAL_NET`. |
| **Tùy chọn (Options)** | `msg:"GET on wire"; flow:established,to_server; content:"GET"; http_method; sid:12345; rev:3;` | Khớp các yêu cầu HTTP `GET` từ máy khách tới máy chủ trong phiên đã thiết lập, ghi thông báo `"GET on wire"` với mã chữ ký `12345` (phiên bản `3`). |

## Các Lệnh Thực thi & Phân tích Dữ liệu Nhật ký

| Bước Thực hiện | Câu lệnh | Kết quả & Phát hiện Chính |
| :--- | :--- | :--- |
| **1. Chạy lại PCAP với Quy tắc Tùy chỉnh** | `sudo suricata -r sample.pcap -S custom.rules -k none` | Xử lý tệp `sample.pcap` bằng `custom.rules` và tắt kiểm tra checksum (`-k none`) khi phát lại tệp bắt gói tin tĩnh. |
| **2. Kiểm tra Nhanh Cảnh báo (`fast.log`)** | `cat /var/log/suricata/fast.log` | Xác nhận 2 cảnh báo TCP `[1:12345:3] GET on wire` phát sinh từ `172.21.224.2` tới máy chủ HTTP bên ngoài (`142.250.1.139:80`). |
| **3. Trích xuất Nhật ký Cấu trúc (`eve.json`)** | `jq -c "[.timestamp,.flow_id,.alert.signature,.proto,.dest_ip]" /var/log/suricata/eve.json` | Trích xuất các trường JSON cho thấy mức độ nghiêm trọng `severity: 3`, chữ ký `"GET on wire"`, và các IP đích `142.250.1.139`, `142.250.1.102`. |
| **4. Đối chiếu Luồng Mạng (`flow_id`)** | `jq "select(.flow_id==14500150016149)" /var/log/suricata/eve.json` | Liên kết toàn bộ cảnh báo, siêu dữ liệu HTTP và bản ghi luồng mạng có chung mã định danh phiên 16 chữ số `flow_id`. |

## Bài học Nghiệp vụ Chuyên viên Bảo mật (Security Analyst Takeaways)
- **So sánh `fast.log` và `eve.json`:** Tệp `fast.log` hiển thị tóm tắt một dòng tiện lợi cho việc kiểm thử nhanh quy tắc nhưng đã lỗi thời cho công tác điều tra chuyên sâu. **`eve.json`** là chuẩn mực hiện đại sẵn sàng tích hợp SIEM nhờ cấu trúc JSON lưu giữ đầy đủ siêu dữ liệu (`flow_id`, tiêu đề HTTP, thông tin TLS, tải trọng) phục vụ săn tìm mối đe dọa.
- **Tương quan Luồng Mạng qua `flow_id`:** Truy vấn `eve.json` theo `flow_id` giúp chuyên viên SOC chuyển đổi liền mạch từ một cảnh báo IDS sang toàn bộ lịch sử kết nối và dữ liệu tầng ứng dụng của chính phiên mạng đó.
