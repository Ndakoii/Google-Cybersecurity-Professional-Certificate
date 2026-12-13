# Incident Handler's Journal

**Course:** Course 6 — *Sound the Alarm: Detection and Response*  
**Focus Areas:** Incident Documentation (5 W's), Ransomware Triage, Spear Phishing Analysis, EDR & Backup Verification  
**Language:** English (Primary) | Vietnamese Translation Below  
**Status:** `Completed`  

---

## Entry 1: Healthcare Clinic Ransomware Attack
- **Date:** December 8, 2026
- **Entry:** 1
- **Description:** Initial incident documentation of a ransomware attack against a small U.S. healthcare clinic triggered by a targeted phishing email.
- **Tool(s) Used:** N/A (Initial incident report and triage review)

### The 5 W's
- **Who caused the incident?** An organized group of unethical hackers known for targeting organizations in the healthcare and transportation sectors caused the incident.
- **What happened?** Employees received targeted phishing emails containing a malicious attachment; once downloaded, it deployed ransomware that encrypted critical medical records and displayed a ransom note demanding payment for a decryption key.
- **When did the incident occur?** The security incident occurred on a Tuesday morning at approximately 9:00 a.m.
- **Where did the incident happen?** The incident took place on the computer systems and internal network of a small U.S. primary-care healthcare clinic.
- **Why did the incident happen?** The attackers exploited human vulnerability via social engineering (phishing) and capitalized on gaps in email filtering and endpoint protection to execute ransomware for financial extortion.

### Additional Notes
Important follow-up questions include whether the clinic maintained offline, immutable backups to restore patient records without paying the ransom, and whether endpoint detection and response (EDR) logs are available to trace the initial infection vector. Implementing email attachment sandboxing and regular phishing awareness training will be critical during the post-incident lessons-learned phase.

---

## Entry 2: Phishing & Malicious Attachment (`bfsvc.exe` / Flagpro Trojan)
- **Date:** December 12, 2026
- **Entry:** 2
- **Description:** Triage, threat-intelligence verification, and formal SOC Phishing Playbook (Steps 1–3.2) escalation of an IDS alert triggered after an employee opened a password-protected phishing attachment, dropping unauthorized executables (`bfsvc.exe`) on a corporate workstation.
- **Tool(s) Used:** Intrusion Detection System (IDS), VirusTotal Threat Intelligence, Phishing Playbook (Version 1.0), SOC Alert Ticketing System, MITRE ATT&CK® Framework

### The 5 W's
- **Who caused the incident?** An external adversary attributed via VirusTotal community and sandbox intelligence to the **BlackTech** threat group, deploying the **Flagpro** Trojan backdoor (`Win32.Trojan.FlagPro`).
- **What happened?** At 1:11 p.m., an employee received a spear-phishing email with a password-protected attachment and decryption password in the email body. Opening the file at 1:13 p.m. executed `bfsvc.exe` (SHA256: `54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`, MD5: `9fdac7846cdf85255781c3982a6b80b2`), writing multiple unauthorized executables at 1:15 p.m. and attempting outbound HTTP C2 communication (`http://org.misecure.com/index.html` → `207.148.109.242`).
- **When did the incident occur?** Initial phishing delivery occurred at 1:11 p.m., execution at 1:13 p.m., unauthorized file creation at 1:15 p.m., and IDS alert generation at 1:20 p.m. on December 12, 2026.
- **Where did the incident happen?** On an internal employee workstation within the corporate network, communicating externally with C2 domain `org.misecure.com` (`207.148.109.242`).
- **Why did the incident happen?** The attacker used password protection to evade automated email gateway antivirus scanning and leveraged social engineering to trick the user into unlocking and executing the Flagpro payload (MITRE ATT&CK: `TA0011` Command and Control, `TA0005` Defense Evasion, `TA0009` Input Capture).

### Additional Notes
VirusTotal analysis confirmed >50 vendor detections and a negative community score for the `bfsvc.exe` hash. Following **Phishing Playbook (Version 1.0)** Steps 1 through 3.2, the alert ticket status was moved from `Investigating` to **`Escalated`** and formally escalated to **Level-2 SOC** with documented SHA256/C2 evidence and escalation rationale. Immediate Tier-2 containment requires isolating the affected workstation, blocking `org.misecure.com` and `207.148.109.242` at the perimeter firewall/DNS sinkhole, hunting across SIEM/EDR logs for the SHA256 hash and `bfsvc.exe` artifacts, and resetting credentials in case the Input Capture module captured sensitive keystrokes.

---

## 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)

### Nhật ký Xử lý Sự cố (Incident Handler's Journal)

#### Mục 1: Tấn công Ransomware vào Phòng khám Y tế
- **Ngày ghi nhận (Date):** 08/12/2026
- **Số thứ tự (Entry):** 1
- **Mô tả (Description):** Ghi nhận ban đầu về một vụ tấn công mã độc tống tiền (ransomware) nhắm vào một phòng khám y tế nhỏ tại Hoa Kỳ, bắt nguồn từ email lừa đảo có chủ đích (spear phishing).
- **Công cụ sử dụng (Tool(s) Used):** Không áp dụng (Đánh giá báo cáo sự cố ban đầu và phân loại sơ bộ)

##### Phân tích 5 W's
- **Ai gây ra sự cố? (Who):** Một nhóm tin tặc có tổ chức chuyên nhắm mục tiêu vào các doanh nghiệp trong lĩnh vực y tế và vận tải.
- **Chuyện gì đã xảy ra? (What):** Nhân viên nhận được các email lừa đảo chứa tệp đính kèm độc hại; sau khi tải về, mã độc ransomware được kích hoạt, mã hóa toàn bộ hồ sơ bệnh án quan trọng và hiển thị thông báo đòi tiền chuộc để đổi lấy khóa giải mã.
- **Sự cố xảy ra khi nào? (When):** Sự cố bảo mật xảy ra vào khoảng 9:00 sáng một ngày thứ Ba.
- **Sự cố xảy ra ở đâu? (Where):** Trên hệ thống máy tính và mạng nội bộ của một phòng khám chăm sóc sức khỏe ban đầu quy mô nhỏ tại Hoa Kỳ.
- **Tại sao sự cố xảy ra? (Why):** Kẻ tấn công đã khai thác điểm yếu tâm lý con người thông qua kỹ nghệ xã hội (phishing), kết hợp với thiếu sót trong bộ lọc email và bảo vệ thiết bị đầu cuối nhằm mục đích tống tiền tài chính.

##### Ghi chú Bổ sung (Additional Notes)
Các câu hỏi cần xác minh tiếp theo bao gồm: phòng khám có duy trì bản sao lưu ngoại tuyến (offline/immutable backups) để khôi phục dữ liệu bệnh nhân mà không cần trả tiền chuộc hay không, và liệu có nhật ký EDR để truy vết điểm xâm nhập ban đầu hay không. Việc triển khai cơ chế kiểm tra tệp đính kèm trong môi trường cách ly (sandboxing) và đào tạo nhận thức an toàn thông tin định kỳ sẽ là ưu tiên hàng đầu trong giai đoạn rút kinh nghiệm sau sự cố.

---

#### Mục 2: Tấn công Phishing & Tệp đính kèm Độc hại (`bfsvc.exe` / Flagpro Trojan)
- **Ngày ghi nhận (Date):** 12/12/2026
- **Số thứ tự (Entry):** 2
- **Mô tả (Description):** Phân loại, xác minh tình báo mối đe dọa và chuyển cấp theo Phishing Playbook (Bước 1–3.2) cho cảnh báo IDS phát sinh sau khi một nhân viên mở tệp đính kèm lừa đảo có đặt mật khẩu, tạo ra các tệp thực thi trái phép (`bfsvc.exe`) trên máy trạm công ty.
- **Công cụ sử dụng (Tool(s) Used):** Hệ thống Phát hiện Xâm nhập (IDS), VirusTotal Threat Intelligence, Phishing Playbook (Phiên bản 1.0), Hệ thống Quản lý Ticket SOC, Khung MITRE ATT&CK®

##### Phân tích 5 W's
- **Ai gây ra sự cố? (Who):** Nhóm tin tặc bên ngoài được quy kết qua dữ liệu VirusTotal là **BlackTech**, sử dụng mã độc Trojan cửa hậu **Flagpro** (`Win32.Trojan.FlagPro`).
- **Chuyện gì đã xảy ra? (What):** Lúc 1:11 p.m., nhân viên nhận email lừa đảo kèm tệp đặt mật khẩu và mật khẩu giải nén trong nội dung thư. Sau khi mở tệp lúc 1:13 p.m., tải trọng `bfsvc.exe` (SHA256: `54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`, MD5: `9fdac7846cdf85255781c3982a6b80b2`) được kích hoạt, tạo nhiều tệp thực thi trái phép lúc 1:15 p.m. và gửi kết nối HTTP C2 ra ngoài tới `http://org.misecure.com/index.html` (`207.148.109.242`).
- **Sự cố xảy ra khi nào? (When):** Email gửi lúc 1:11 p.m., người dùng mở tệp lúc 1:13 p.m., tạo tệp thực thi trái phép lúc 1:15 p.m. và IDS phát cảnh báo lúc 1:20 p.m. ngày 12/12/2026.
- **Sự cố xảy ra ở đâu? (Where):** Trên máy trạm của nhân viên trong mạng nội bộ doanh nghiệp, kết nối ra ngoài tới tên miền C2 `org.misecure.com` (`207.148.109.242`).
- **Tại sao sự cố xảy ra? (Why):** Kẻ tấn công đặt mật khẩu tệp đính kèm để qua mặt trình quét antivirus tại cổng email và lợi dụng kỹ nghệ xã hội khiến người dùng tự mở khóa thực thi mã độc Flagpro (MITRE ATT&CK: `TA0011` Command and Control, `TA0005` Defense Evasion, `TA0009` Input Capture).

##### Ghi chú Bổ sung (Additional Notes)
Kết quả VirusTotal xác nhận hơn 50 hãng bảo mật phát hiện độc hại cùng điểm cộng đồng âm cho mã băm `bfsvc.exe`. Tuân thủ **Phishing Playbook (Phiên bản 1.0)** từ Bước 1 đến Bước 3.2, trạng thái ticket cảnh báo đã được chuyển từ `Investigating` sang **`Escalated`** và chuyển cấp chính thức lên **SOC Tier 2** kèm đầy đủ bằng chứng SHA256/C2 và 3 lý do chuyển cấp. Biện pháp cô lập khẩn cấp gồm cách ly máy trạm bị nhiễm, chặn `org.misecure.com` và `207.148.109.242` trên tường lửa/DNS, săn tìm dấu vết mã băm SHA256 và `bfsvc.exe` trên toàn bộ log SIEM/EDR, đồng thời đặt lại mật khẩu tài khoản phòng ngừa mô-đun ghi nhận thao tác phím (Input Capture).
