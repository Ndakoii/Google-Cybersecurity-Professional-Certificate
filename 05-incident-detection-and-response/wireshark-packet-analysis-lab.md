# Packet Capture Analysis with Wireshark
- **Course:** Course 6 — Sound the Alarm: Detection and Response (Module 2: Network Traffic Analysis)
- **Date:** December 11, 2026
- **Tools Used:** Wireshark (Network Protocol Analyzer), Sample Packet Capture (`sample.pcap`)
- **Focus Areas:** Packet Inspection, OSI/TCP-IP Layer Analysis, Display Filters, DNS & HTTP Traffic Triage
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Analyzed a captured network traffic file (`sample.pcap`) in Wireshark to investigate network communications involving the local gateway (`42:01:ac:15:e0:02`), cloud metadata infrastructure (`169.254.169.254`), and an external web server (`opensource.google.com` / `142.250.1.139`). By applying targeted display filters across Ethernet, IPv4, UDP, TCP, ICMP, and DNS layers, key session parameters, protocol headers, and HTTP `curl` user-agent payloads were extracted and verified.

## Investigation Findings & Layer Breakdown

| Investigation Task | Wireshark Display Filter | Key Technical Findings |
| :--- | :--- | :--- |
| **ICMP Ping Discovery** | *(Visual coloring / scroll)* | Identified `Echo (ping) request` packets operating over the **ICMP** protocol. |
| **Web Server Traffic** | `ip.addr == 142.250.1.139` | Isolated TCP and HTTP traffic to/from `142.250.1.139` targeting **TCP Destination Port 80**. |
| **Gateway MAC Inspection** | `eth.addr == 42:01:ac:15:e0:02` | Examined Layer 2 Ethernet II framing; first matching packet carried **TCP** traffic inside IPv4. |
| **DNS Name Resolution** | `udp.port == 53` | Verified DNS query for `opensource.google.com` resolved to IPv4 address **`142.250.1.139`** in the DNS Answers section. |
| **TCP Header & Metadata** | `tcp.port == 80` | Inspected initial TCP packet to `169.254.169.254`: **Frame Length:** `54 bytes`, **IPv4 Header Length:** `20 bytes`, **TTL:** `64`. |
| **Payload Inspection** | `tcp contains "curl"` | Filtered TCP stream payloads to isolate HTTP requests initiated via the `curl` command-line utility. |

## Security Analyst Takeaways
- **Layered Triage:** Combining Layer 2 (`eth.addr`), Layer 3 (`ip.src`, `ip.dst`), Layer 4 (`tcp.port`, `udp.port`), and Layer 7 payload filters (`tcp contains`) allows analysts to rapidly narrow down thousands of packets to specific sessions of interest.
- **Frame & Header Verification:** A `54-byte` Ethernet frame containing a `20-byte` IPv4 header and `20-byte` TCP header confirms a header-only control packet (14B Ethernet + 20B IP + 20B TCP) carrying zero application payload.
- **Suspicious Tool Detection:** Payload string filters such as `tcp contains "curl"` help detect automated scripts, command-line downloads, or potential command-and-control (C2) staging over unencrypted HTTP.

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Phân tích Gói tin Mạng với Wireshark (Packet Capture Analysis with Wireshark)
- **Khóa học:** Course 6 — Sound the Alarm: Detection and Response (Module 2: Phân tích Lưu lượng Mạng)
- **Ngày thực hiện:** 11/12/2026
- **Công cụ sử dụng:** Wireshark (Trình phân tích giao thức mạng), Tệp bắt gói tin mẫu (`sample.pcap`)
- **Trọng tâm:** Kiểm tra gói tin, Phân tích các tầng OSI/TCP-IP, Bộ lọc hiển thị (Display Filters), Điều tra lưu lượng DNS & HTTP
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Thực hiện phân tích tệp lưu lượng mạng (`sample.pcap`) bằng Wireshark nhằm điều tra các phiên giao tiếp mạng liên quan đến cổng mạng nội bộ (`42:01:ac:15:e0:02`), hạ tầng metadata đám mây (`169.254.169.254`) và máy chủ web bên ngoài (`opensource.google.com` / `142.250.1.139`). Thông qua việc áp dụng các bộ lọc hiển thị chuyên biệt trên các tầng Ethernet, IPv4, UDP, TCP, ICMP và DNS, các tham số phiên kết nối, tiêu đề giao thức và nội dung tải trọng HTTP từ công cụ `curl` đã được trích xuất và xác minh.

## Kết quả Phân tích & Chi tiết Các tầng Mạng

| Hạng mục Điều tra | Bộ lọc Wireshark | Phát hiện Kỹ thuật Chính |
| :--- | :--- | :--- |
| **Phát hiện Ping ICMP** | *(Quy tắc màu / Cuộn danh sách)* | Xác định các gói `Echo (ping) request` hoạt động trên giao thức **ICMP**. |
| **Lưu lượng Máy chủ Web** | `ip.addr == 142.250.1.139` | Cô lập lưu lượng TCP và HTTP đến/đi từ `142.250.1.139` nhắm tới **cổng đích TCP 80**. |
| **Kiểm tra Địa chỉ MAC** | `eth.addr == 42:01:ac:15:e0:02` | Phân tích khung Ethernet II (Tầng 2); gói đầu tiên mang giao thức **TCP** bên trong gói tin IPv4. |
| **Phân giải Tên miền DNS** | `udp.port == 53` | Xác nhận truy vấn DNS cho `opensource.google.com` được phân giải thành địa chỉ IPv4 **`142.250.1.139`** trong mục DNS Answers. |
| **Tiêu đề TCP & Metadata** | `tcp.port == 80` | Kiểm tra gói TCP đầu tiên gửi tới `169.254.169.254`: **Frame Length:** `54 bytes`, **IPv4 Header Length:** `20 bytes`, **TTL:** `64`. |
| **Kiểm tra Tải trọng (Payload)** | `tcp contains "curl"` | Lọc dữ liệu tải trọng luồng TCP để phát hiện các yêu cầu HTTP được gửi bằng công cụ dòng lệnh `curl`. |

## Bài học Nghiệp vụ Chuyên viên Bảo mật (Security Analyst Takeaways)
- **Phân loại theo Tầng mạng:** Kết hợp bộ lọc Tầng 2 (`eth.addr`), Tầng 3 (`ip.src`, `ip.dst`), Tầng 4 (`tcp.port`, `udp.port`) và bộ lọc nội dung Tầng 7 (`tcp contains`) giúp chuyên viên SOC thu hẹp hàng nghìn gói tin xuống đúng phiên kết nối nghi vấn chỉ trong vài giây.
- **Đối chiếu Kích thước Khung & Tiêu đề:** Một khung Ethernet dài `54 bytes` chứa tiêu đề IPv4 `20 bytes` và tiêu đề TCP `20 bytes` cho thấy đây là gói tin điều khiển thuần tiêu đề (14B Ethernet + 20B IP + 20B TCP) và không mang tải trọng ứng dụng.
- **Phát hiện Công cụ Dòng lệnh:** Bộ lọc chuỗi tải trọng như `tcp contains "curl"` hỗ trợ phát hiện các tập lệnh tự động, hành vi tải tệp qua dòng lệnh hoặc lưu lượng điều khiển (C2) chạy qua HTTP không mã hóa.
