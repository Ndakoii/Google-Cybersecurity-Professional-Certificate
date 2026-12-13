# Phishing Incident Response Using a SOC Playbook
- **Course:** Course 6 — Sound the Alarm: Detection and Response (Module 3: Create and Use Documentation)
- **Date:** December 12, 2026
- **Tools & Frameworks:** Phishing Playbook (Version 1.0), SOC Alert Ticketing System, VirusTotal Threat Intelligence, 5 W's Triage Method
- **Focus Areas:** Standard Operating Procedures (SOPs), Alert Triage, Evidence Documentation, Tier-2 Escalation
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Executive Summary
Executed a structured incident response workflow using the organization's **Phishing Playbook (Version 1.0)** to triage, investigate, and escalate a confirmed spear-phishing incident. Following the playbook's decision flowchart from alert intake (Step 1) through artifact verification (Steps 3.0–3.1) and escalation (Step 3.2), the alert ticket was updated from `Investigating` to `Escalated` with documented threat intelligence findings (`Flagpro` Trojan, SHA256 `54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`) for immediate Level-2 SOC containment.

## Playbook Execution Workflow

| Playbook Step | Action Taken | Verification Outcome |
| :--- | :--- | :--- |
| **Step 1: Receive Phishing Alert** | Opened the incoming phishing alert ticket and changed status dropdown to `Investigating`. | Confirmed alert intake and initiated incident documentation. |
| **Step 2: Evaluate the Alert** | Analyzed alert severity, sender/receiver metadata, email body lures, and attachment behavior using the 5 W's. | Identified high-severity indicators: password-protected attachment with decryption password embedded in the email body to evade gateway scanning. |
| **Step 3.0: Links or Attachments?** | Inspected email structure without opening the file on a production host. | **Yes** — Confirmed presence of an executable attachment (`bfsvc.exe`). Proceeded to Step 3.1. |
| **Step 3.1: Malicious Verification** | Queried the attachment's SHA256 hash (`54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`) on VirusTotal. | **Yes** — Verified malicious (>50 vendor detections for **Flagpro** Trojan; C2 domain `org.misecure.com` / `207.148.109.242`). Proceeded to Step 3.2. |
| **Step 3.2: Update Ticket & Escalate** | Updated ticket status to `Escalated`, documented summary and 3 escalation reasons in `Ticket comments`, and notified Tier-2 SOC. | Escalated for endpoint isolation, malware eradication, and network IOC blocking. |

## Escalated Alert Ticket Documentation (`Ticket comments`)
> **Incident Summary:** A high-severity phishing alert was triggered after an employee received an email containing a password-protected attachment, unlocked it using the password provided in the message body, and executed a malicious payload that created unauthorized executable files (`bfsvc.exe`) on the endpoint.
>
> **Escalation Rationale:** Per Step 3.0, Step 3.1, and Step 3.2 of the Phishing Playbook, this ticket is being escalated to a Level-2 SOC analyst for the following reasons:
> 1. **Confirmed Malicious Attachment Hash:** Threat intelligence analysis on VirusTotal confirmed that the attachment's SHA256 hash (`54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`) is flagged by over 50 security vendors as the **Flagpro** Trojan backdoor (`Win32.Trojan.FlagPro`).
> 2. **Confirmed Endpoint Execution & C2 Activity:** The employee opened the attachment, resulting in unauthorized executable creation on the workstation and outbound Command-and-Control (C2) communication attempts to `org.misecure.com` (`207.148.109.242`).
> 3. **Social Engineering & Defense Evasion Indicators:** The email exhibited classic phishing indicators—including urgency/lure tactics and providing a password in the email body to bypass automated email gateway scanning—requiring immediate host isolation and Tier-2 containment.

## Security Analyst Takeaways
- **Standardized Decision-Making:** Following a documented playbook eliminates guesswork under pressure, ensuring consistent artifact handling (never opening suspicious files outside an isolated sandbox) and timely escalation criteria.
- **Actionable Escalation Notes:** Concise, evidence-backed ticket comments containing verified hashes, C2 infrastructure, and timeline facts enable Tier-2 responders to initiate host containment immediately without repeating Tier-1 triage.

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Ứng phó Sự cố Phishing Sử dụng Quy trình Playbook của SOC
- **Khóa học:** Course 6 — Sound the Alarm: Detection and Response (Module 3: Tạo và Sử dụng Tài liệu)
- **Ngày thực hiện:** 12/12/2026
- **Công cụ & Khung quy trình:** Phishing Playbook (Phiên bản 1.0), Hệ thống Quản lý Ticket SOC, VirusTotal Threat Intelligence, Phương pháp phân loại 5 W's
- **Trọng tâm:** Quy trình vận hành chuẩn (SOPs), Phân loại cảnh báo, Ghi chép bằng chứng, Chuyển cấp xử lý (Tier-2 Escalation)
- **Trạng thái:** Hoàn thành

## Tóm tắt Điều tra (Executive Summary)
Thực thi quy trình ứng phó sự cố chuẩn hóa dựa trên **Phishing Playbook (Phiên bản 1.0)** của tổ chức để phân loại, điều tra và chuyển cấp một vụ tấn công lừa đảo có chủ đích (spear-phishing). Tuân thủ lưu đồ quyết định từ bước tiếp nhận cảnh báo (Bước 1), xác minh tệp đính kèm (Bước 3.0–3.1) đến chuyển cấp xử lý (Bước 3.2), phiếu cảnh báo đã được cập nhật trạng thái từ `Investigating` sang `Escalated` kèm đầy đủ bằng chứng tình báo mối đe dọa (Trojan **Flagpro**, SHA256 `54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`) để chuyên viên SOC Tier 2 tiến hành cô lập ngay lập tức.

## Quy trình Thực thi Playbook

| Bước trong Playbook | Hành động Thực hiện | Kết quả Xác minh |
| :--- | :--- | :--- |
| **Bước 1: Tiếp nhận Cảnh báo** | Mở phiếu cảnh báo phishing và chuyển trạng thái sang `Investigating`. | Xác nhận tiếp nhận sự cố và bắt đầu ghi chép nhật ký xử lý. |
| **Bước 2: Đánh giá Cảnh báo** | Phân tích mức độ nghiêm trọng, thông tin người gửi/nhận, nội dung email và hành vi tệp đính kèm theo 5 W's. | Phát hiện dấu hiệu nghiêm trọng: tệp đính kèm đặt mật khẩu kèm mật khẩu giải nén trong email để né tránh bộ lọc cổng email. |
| **Bước 3.0: Có Liên kết hay Tệp đính kèm?** | Kiểm tra cấu trúc email mà không mở trực tiếp tệp trên máy trạm làm việc. | **Có (Yes)** — Xác nhận email chứa tệp đính kèm thực thi (`bfsvc.exe`). Chuyển sang Bước 3.1. |
| **Bước 3.1: Xác minh Độc hại** | Tra cứu mã băm SHA256 (`54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`) trên VirusTotal. | **Có (Yes)** — Xác nhận là mã độc (>50 hãng bảo mật cảnh báo Trojan **Flagpro**; tên miền C2 `org.misecure.com` / `207.148.109.242`). Chuyển sang Bước 3.2. |
| **Bước 3.2: Cập nhật Ticket & Chuyển cấp** | Chuyển trạng thái phiếu sang `Escalated`, ghi tóm tắt và 3 lý do chuyển cấp vào `Ticket comments`, thông báo cho SOC Tier 2. | Chuyển cấp để cô lập máy trạm, gỡ bỏ mã độc và chặn các IoCs trên tường lửa/DNS. |

## Bài học Nghiệp vụ Chuyên viên Bảo mật (Security Analyst Takeaways)
- **Chuẩn hóa Quyết định Ứng phó:** Tuân thủ playbook giúp loại bỏ sai sót dưới áp lực thời gian, đảm bảo quy tắc an toàn khi xử lý bằng chứng (tuyệt đối không mở tệp nghi vấn ngoài môi trường sandbox cách ly) và xác định đúng ngưỡng chuyển cấp.
- **Ghi chú Chuyển cấp Giá trị Cao:** Phần bình luận ticket súc tích, đầy đủ mã băm đã xác thực, hạ tầng C2 và mốc thời gian giúp đội ngũ Tier 2 bắt tay ngay vào việc cô lập hệ thống mà không phải điều tra lại từ đầu.
