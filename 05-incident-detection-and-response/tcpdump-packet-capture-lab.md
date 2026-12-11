# Live Network Packet Capture & Analysis with tcpdump
- **Course:** Course 6 — Sound the Alarm: Detection and Response (Module 2: Network Traffic Analysis)
- **Date:** December 11, 2026
- **Tools Used:** `tcpdump` (CLI Packet Analyzer), `ifconfig`, `curl`, Linux Bash Shell
- **Focus Areas:** Network Interface Enumeration, Live Packet Sniffing, PCAP File Generation, Hex/ASCII Payload Inspection
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Used the command-line network protocol analyzer `tcpdump` in a Linux environment to enumerate active network interfaces, capture live TCP/HTTP traffic generated via `curl opensource.google.com`, write filtered packets to a `.pcap` file (`capture.pcap`), and inspect detailed packet headers as well as raw hexadecimal and ASCII payloads without triggering DNS/port name resolution (`-nn`).

## Command Execution & Technical Breakdown

| Lab Task | Command Executed | Options & Operational Purpose |
| :--- | :--- | :--- |
| **1. Enumerate Network Interfaces** | `sudo ifconfig`<br>`sudo tcpdump -D` | Identified the active Ethernet interface (`eth0`) and loopback interface (`lo`) available for packet capture. |
| **2. Live Traffic Inspection** | `sudo tcpdump -i eth0 -v -c5` | Captured 5 live packets on `eth0` with verbose output (`-v`) to inspect timestamps, TTL, IPv4 protocol IDs (`TCP (6)`), traffic flow direction (`>`), and TCP flags (`[P.]`, `[.]`). |
| **3. Filtered PCAP Capture** | `sudo tcpdump -i eth0 -nn -c9 port 80 -w capture.pcap &`<br>`curl opensource.google.com` | Ran background capture on `eth0` for 9 HTTP packets (`port 80`), disabled name resolution (`-nn`), generated traffic with `curl`, and wrote output to `capture.pcap`. |
| **4. Offline Header & Payload Analysis** | `sudo tcpdump -nn -r capture.pcap -v`<br>`sudo tcpdump -nn -r capture.pcap -X` | Read saved packets from `capture.pcap` (`-r`) to verify TCP three-way handshake flags (`[S]`, `[S.]`) and inspect raw hexadecimal and ASCII payload bytes (`-X`). |

## Security Analyst Takeaways
- **Operational Security (`-nn` Flag):** Disabling IP address and port name resolution with `-nn` during live capture or offline PCAP analysis speeds up output and prevents generating outbound DNS queries that could tip off an adversary during an active incident investigation.
- **CLI Triage Advantage:** Unlike GUI tools such as Wireshark, `tcpdump` runs natively over SSH on headless Linux servers, making it indispensable for rapid packet capture (`-w`) during live incident containment.
- **Hex/ASCII Forensics (`-X` Flag):** Inspecting raw hexadecimal and ASCII representations directly in the terminal enables analysts to spot plaintext HTTP headers, embedded URLs, or anomalous payload signatures.

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Bắt và Phân tích Gói tin Trực tiếp với tcpdump (Live Network Packet Capture & Analysis with tcpdump)
- **Khóa học:** Course 6 — Sound the Alarm: Detection and Response (Module 2: Phân tích Lưu lượng Mạng)
- **Ngày thực hiện:** 11/12/2026
- **Công cụ sử dụng:** `tcpdump` (Công cụ phân tích gói tin dòng lệnh), `ifconfig`, `curl`, Linux Bash Shell
- **Trọng tâm:** Liệt kê giao diện mạng, Bắt gói tin trực tiếp, Xuất tệp PCAP, Kiểm tra tải trọng Hex/ASCII
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Sử dụng công cụ phân tích giao thức mạng dòng lệnh `tcpdump` trên môi trường Linux để xác định các giao diện mạng đang hoạt động, bắt lưu lượng TCP/HTTP trực tiếp được tạo ra từ lệnh `curl opensource.google.com`, lưu các gói tin đã lọc vào tệp `.pcap` (`capture.pcap`), và phân tích chi tiết tiêu đề gói tin cũng như dữ liệu tải trọng thô ở định dạng thập lục phân (Hex) và ASCII mà không thực hiện phân giải tên miền/cổng (`-nn`).

## Chi tiết Câu lệnh & Phân tích Kỹ thuật

| Nhiệm vụ Lab | Câu lệnh Thực thi | Tham số & Mục đích Nghiệp vụ |
| :--- | :--- | :--- |
| **1. Liệt kê Giao diện Mạng** | `sudo ifconfig`<br>`sudo tcpdump -D` | Xác định card mạng Ethernet đang hoạt động (`eth0`) và giao diện loopback (`lo`) sẵn sàng cho việc bắt gói tin. |
| **2. Giám sát Lưu lượng Trực tiếp** | `sudo tcpdump -i eth0 -v -c5` | Bắt 5 gói tin trực tiếp trên `eth0` ở chế độ chi tiết (`-v`) để kiểm tra dấu thời gian, TTL, giao thức IPv4 (`TCP (6)`), hướng luồng dữ liệu (`>`) và cờ TCP (`[P.]`, `[.]`). |
| **3. Bắt & Lưu Tệp PCAP** | `sudo tcpdump -i eth0 -nn -c9 port 80 -w capture.pcap &`<br>`curl opensource.google.com` | Chạy ngầm tiến trình bắt 9 gói tin HTTP (`port 80`) trên `eth0`, tắt phân giải tên (`-nn`), tạo lưu lượng bằng `curl` và ghi dữ liệu ra tệp `capture.pcap`. |
| **4. Phân tích Tiêu đề & Tải trọng** | `sudo tcpdump -nn -r capture.pcap -v`<br>`sudo tcpdump -nn -r capture.pcap -X` | Đọc lại các gói tin từ `capture.pcap` (`-r`) để xác minh cờ bắt tay ba bước TCP (`[S]`, `[S.]`) và kiểm tra dữ liệu tải trọng thô dưới dạng Hex và ASCII (`-X`). |

## Bài học Nghiệp vụ Chuyên viên Bảo mật (Security Analyst Takeaways)
- **Bảo mật Vận hành (Tham số `-nn`):** Việc tắt tính năng phân giải tên miền và tên cổng bằng `-nn` vừa giúp tăng tốc độ xử lý, vừa ngăn chặn phát sinh các truy vấn DNS ra bên ngoài có thể làm lộ quá trình điều tra cho kẻ tấn công.
- **Ưu thế Xử lý trên Dòng lệnh:** Khác với công cụ giao diện đồ họa như Wireshark, `tcpdump` hoạt động trực tiếp qua SSH trên các máy chủ Linux không có giao diện (headless servers), cực kỳ hữu ích để thu thập bằng chứng mạng (`-w`) ngay khi đang cô lập sự cố.
- **Điều tra Số qua Hex/ASCII (Tham số `-X`):** Kiểm tra trực tiếp dữ liệu thô dạng thập lục phân và ký tự ASCII ngay trên terminal giúp chuyên viên SOC phát hiện nhanh các tiêu đề HTTP không mã hóa, URL nhúng hoặc chữ ký mã độc bất thường.
