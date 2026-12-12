# Suspicious File Hash Investigation with VirusTotal & Pyramid of Pain
- **Course:** Course 6 — Sound the Alarm: Detection and Response (Module 3: Incident Detection and Verification)
- **Date:** December 12, 2026
- **Tools Used:** VirusTotal Threat Intelligence, MITRE ATT&CK® Framework, Pyramid of Pain Model
- **Focus Areas:** Malware Hash Triage, Indicator of Compromise (IoC) Extraction, Sandbox Behavior Analysis, Threat Attribution
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Investigated a SOC alert triggered at 1:20 p.m. after an employee downloaded and opened a password-protected email attachment (`bfsvc.exe`), resulting in unauthorized executable creation on the endpoint. Using VirusTotal to analyze the file's SHA256 hash (`54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`), the artifact was confirmed malicious (>50 security vendors flagging it, negative community score) and attributed to **Flagpro**, a Trojan backdoor linked to the **BlackTech** threat group. Extracted Indicators of Compromise (IoCs) were mapped across all six tiers of the **Pyramid of Pain**.

## Incident Timeline
- **1:11 p.m.:** Employee receives a spear-phishing email containing a password-protected attachment and the decryption password in the email body.
- **1:13 p.m.:** Employee downloads and unlocks the attachment, executing the malicious payload.
- **1:15 p.m.:** Multiple unauthorized executable files are written to the employee's workstation.
- **1:20 p.m.:** Intrusion Detection System (IDS) detects the unauthorized executables and generates a SOC alert.

## Pyramid of Pain IoC Mapping

| Pyramid Tier (Difficulty for Adversary) | Extracted Indicator of Compromise (IoC) | VirusTotal Source Tab |
| :--- | :--- | :--- |
| **1. Hash Values** *(Trivial)* | **SHA256:** `54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`<br>**MD5:** `9fdac7846cdf85255781c3982a6b80b2` | Detection & Details |
| **2. IP Addresses** *(Easy)* | `207.148.109.242` (C2 server resolving `org.misecure.com`) | Relations & Behavior (DNS Resolutions) |
| **3. Domain Names** *(Simple)* | `org.misecure.com` (Flagged malicious C2 domain) | Relations |
| **4. Network / Host Artifacts** *(Annoying)* | **Network:** Outbound HTTP requests to `http://org.misecure.com/index.html`<br>**Host:** Creation of unauthorized executable `bfsvc.exe` | Behavior (Network & File System) |
| **5. Tools** *(Challenging)* | **Flagpro** Trojan (`Win32.Trojan.FlagPro`) & Input Capture module | Detection & Behavior |
| **6. TTPs** *(Tough)* | **Command and Control (TA0011)**, **Defense Evasion / Software Packing (TA0005)**, **Collection / Input Capture (TA0009)** | Behavior (MITRE ATT&CK Sandbox Reports) |

## Security Analyst Takeaways
- **Defense Evasion via Password Protection:** Attackers frequently place malware inside password-protected archives or documents and include the password in the email body to bypass automated email gateway antivirus scanning.
- **Beyond Static Hashes:** Because adversaries can trivially alter a file's hash by changing a single byte, SOC analysts must pivot from static hash lookups to higher-tier IoCs—such as C2 domains (`org.misecure.com`), network URI patterns, and MITRE ATT&CK TTPs—to build resilient detection rules.

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Điều tra Mã băm Tệp Nghi vấn với VirusTotal & Mô hình Pyramid of Pain
- **Khóa học:** Course 6 — Sound the Alarm: Detection and Response (Module 3: Phát hiện và Xác minh Sự cố)
- **Ngày thực hiện:** 12/12/2026
- **Công cụ sử dụng:** VirusTotal Threat Intelligence, Khung MITRE ATT&CK®, Mô hình Pyramid of Pain
- **Trọng tâm:** Phân loại mã băm mã độc, Trích xuất Chỉ báo Xâm phạm (IoCs), Phân tích hành vi Sandbox, Quy kết nhóm tấn công
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Tiến hành điều tra cảnh báo SOC phát sinh lúc 1:20 chiều sau khi một nhân viên tải xuống và mở tệp đính kèm đặt mật khẩu (`bfsvc.exe`), dẫn đến việc tạo ra hàng loạt tệp thực thi trái phép trên máy trạm. Sử dụng VirusTotal để phân tích mã băm SHA256 (`54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`), tệp tin được xác nhận là mã độc (hơn 50 hãng bảo mật gắn cờ độc hại, điểm cộng đồng âm) và thuộc họ Trojan **Flagpro** do nhóm tấn công **BlackTech** sử dụng. Các chỉ báo xâm phạm (IoCs) trích xuất được đã được phân loại đầy đủ theo 6 tầng của mô hình **Pyramid of Pain**.

## Dòng thời gian Sự cố (Incident Timeline)
- **1:11 p.m.:** Nhân viên nhận được email lừa đảo có tệp đính kèm được bảo vệ bằng mật khẩu kèm mật khẩu mở tệp ngay trong nội dung email.
- **1:13 p.m.:** Nhân viên tải xuống và nhập mật khẩu mở tệp, vô tình kích hoạt tải trọng độc hại.
- **1:15 p.m.:** Nhiều tệp thực thi trái phép được tạo ra trên máy tính của nhân viên.
- **1:20 p.m.:** Hệ thống phát hiện xâm nhập (IDS) phát hiện các tệp thực thi bất thường và gửi cảnh báo tới SOC.

## Phân loại IoCs theo Mô hình Pyramid of Pain

| Tầng Pyramid of Pain (Mức độ khó với Kẻ tấn công) | Chỉ báo Xâm phạm (IoC) Trích xuất | Nguồn trên VirusTotal |
| :--- | :--- | :--- |
| **1. Giá trị Băm (Hash Values)** *(Rất dễ đổi)* | **SHA256:** `54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`<br>**MD5:** `9fdac7846cdf85255781c3982a6b80b2` | Tab Detection & Details |
| **2. Địa chỉ IP (IP Addresses)** *(Dễ đổi)* | `207.148.109.242` (Máy chủ C2 phân giải cho `org.misecure.com`) | Tab Relations & Behavior |
| **3. Tên miền (Domain Names)** *(Đơn giản)* | `org.misecure.com` (Tên miền điều khiển C2 bị gắn cờ độc hại) | Tab Relations |
| **4. Dấu vết Mạng / Máy trạm (Artifacts)** *(Gây phiền toái)* | **Mạng:** Yêu cầu HTTP gửi tới `http://org.misecure.com/index.html`<br>**Máy trạm:** Tạo tệp thực thi trái phép `bfsvc.exe` | Tab Behavior (Mạng & Hệ thống tệp) |
| **5. Công cụ (Tools)** *(Thách thức)* | Mã độc **Flagpro** Trojan (`Win32.Trojan.FlagPro`) & mô-đun thu thập thao tác nhập liệu | Tab Detection & Behavior |
| **6. Chiến thuật, Kỹ thuật & Quy trình (TTPs)** *(Khó nhất)* | **Command and Control (TA0011)**, **Defense Evasion / Software Packing (TA0005)**, **Collection / Input Capture (TA0009)** | Tab Behavior (Báo cáo Sandbox MITRE ATT&CK) |

## Bài học Nghiệp vụ Chuyên viên Bảo mật (Security Analyst Takeaways)
- **Qua mặt kiểm soát bằng mật khẩu:** Kẻ tấn công thường nén hoặc đặt mật khẩu cho tệp đính kèm và gửi kèm mật khẩu trong email để vô hiệu hóa bước quét mã độc tự động tại cổng email.
- **Vượt ra ngoài giá trị băm tĩnh:** Do kẻ tấn công có thể dễ dàng làm thay đổi mã băm của tệp chỉ bằng cách sửa một byte dữ liệu, chuyên viên SOC cần mở rộng điều tra lên các tầng cao hơn như tên miền C2 (`org.misecure.com`), mẫu lưu lượng HTTP và hành vi MITRE ATT&CK để thiết lập quy tắc phát hiện bền vững.
