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
