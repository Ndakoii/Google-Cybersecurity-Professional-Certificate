# Build with AI: An App Prototype (Threat Assessment App)
- **Course:** Course 8 — Put It to Work: Prepare for Cybersecurity Jobs (AI for App Deployment)
- **Date:** December 20, 2026
- **Tools Used:** Google AI Studio (Playground Mode & Build Mode), Vibe Coding / App Planning Workflow
- **Focus Areas:** App Planning, Requirements Gathering, Threat Assessment Automation, Prompt Engineering
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Overview
This portfolio artifact documents the first stage of building an AI-powered **Threat Assessment App** using **Google AI Studio**. Instead of jumping directly into code generation, I followed a structured planning workflow—defining inputs, processing logic, outputs, and goals, identifying weak spots, and consolidating everything into a single specification prompt—to generate a working prototype.

## Part 1: App Concept (4-Part Definition)
- **Inputs:** Sign-in and access logs (timestamp, user ID, IP address, location, login status).
- **Process:** Compare log entries against an escalation playbook to flag anomalies (e.g., impossible travel, repeated failed logins, unauthorized privilege changes).
- **Output:** A structured threat assessment report with severity ratings (Low, Medium, High) and recommended next actions.
- **Goal:** Help cybersecurity analysts quickly triage unusual activity and decide whether to escalate an incident.

## Part 2: Strengthening the Plan (Weak Spots & Rules)

| Weak Spot Identified | Preventive Rule Added to Plan |
| :--- | :--- |
| Routine admin logins or missing log fields could be misclassified as high-severity threats (false positives). | Require the app to flag incomplete logs as "Needs Review" instead of "High" and cross-check against known administrative maintenance windows. |
| Overly complex UI with unnecessary charts could slow down incident triage. | Keep the interface minimal: a single log input box, an "Analyze Logs" button, and a clean severity-sorted results table. |
| Ambiguous severity labels could confuse junior analysts. | Enforce standardized severity definitions (Low / Medium / High) with a one-sentence justification for every flagged event. |

## Part 3: Final Reflection
- **Impact of Planning First:** Planning first shifted my focus from just getting code to run to clearly defining the exact inputs, processing logic, and expected outputs of my threat assessment app. It surfaced important edge cases I hadn't initially considered, such as how the app should handle incomplete log entries, standardize severity ratings, and avoid overwhelming analysts with unnecessary UI features.
- **Value of Catching Weak Spots Early:** The biggest weak spot I caught was that the app could misclassify routine administrative logins or missing log fields as high-severity threats, leading to false positives. Catching this during planning is much better because adding a simple rule to the prompt takes seconds, whereas fixing flawed logic after the app is built requires much more time-consuming debugging and rework.

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Xây dựng với AI: Nguyên mẫu Ứng dụng (Ứng dụng Đánh giá Mối đe dọa)
- **Khóa học:** Course 8 — Put It to Work: Prepare for Cybersecurity Jobs (AI trong Triển khai Ứng dụng)
- **Ngày thực hiện:** 20/12/2026
- **Công cụ sử dụng:** Google AI Studio (Playground Mode & Build Mode), Quy trình Lập kế hoạch Ứng dụng (Vibe Coding)
- **Trọng tâm:** Lập kế hoạch Ứng dụng, Thu thập Yêu cầu, Tự động hóa Đánh giá Mối đe dọa, Kỹ thuật Prompt
- **Trạng thái:** Hoàn thành

## Tổng quan (Overview)
Tài liệu portfolio này ghi lại giai đoạn đầu tiên trong quá trình xây dựng **Ứng dụng Đánh giá Mối đe dọa (Threat Assessment App)** bằng **Google AI Studio**. Thay vì viết code ngay lập tức, tôi áp dụng quy trình lập kế hoạch có cấu trúc—xác định rõ đầu vào, xử lý, đầu ra, mục tiêu, tìm ra các điểm yếu tiềm ẩn và tổng hợp thành một prompt đặc tả duy nhất—để tạo ra bản nguyên mẫu (prototype) hoạt động được.

## Phần 1: Ý tưởng Ứng dụng (Mô tả 4 phần)
- **Đầu vào (Inputs):** Nhật ký đăng nhập và truy cập (thời gian, ID người dùng, địa chỉ IP, vị trí, trạng thái đăng nhập).
- **Xử lý (Process):** Đối chiếu các bản ghi log với cẩm nang xử lý sự cố (escalation playbook) để phát hiện bất thường (như đăng nhập từ hai vị trí địa lý bất khả thi, đăng nhập sai nhiều lần, thay đổi quyền trái phép).
- **Đầu ra (Output):** Báo cáo đánh giá mối đe dọa có cấu trúc kèm mức độ nghiêm trọng (Thấp, Trung bình, Cao) và hành động khuyến nghị.
- **Mục tiêu (Goal):** Giúp chuyên viên an ninh mạng phân loại nhanh hoạt động bất thường và quyết định có cần chuyển cấp xử lý sự cố hay không.

## Phần 2: Củng cố Kế hoạch (Điểm yếu & Quy tắc Khắc phục)

| Điểm yếu Phát hiện | Quy tắc Phòng ngừa Bổ sung |
| :--- | :--- |
| Đăng nhập quản trị định kỳ hoặc log thiếu trường dữ liệu có thể bị gắn nhầm là mối đe dọa mức Cao (dương tính giả). | Yêu cầu ứng dụng gắn nhãn log thiếu dữ liệu là "Cần xem xét" thay vì "Cao" và đối chiếu với khung giờ bảo trì quản trị. |
| Giao diện quá phức tạp với nhiều biểu đồ thừa làm chậm quá trình phân loại sự cố. | Giữ giao diện tối giản: một ô nhập log, một nút "Analyze Logs" và bảng kết quả sắp xếp theo mức độ nghiêm trọng. |
| Nhãn mức độ nghiêm trọng mơ hồ dễ gây nhầm lẫn cho chuyên viên mới. | Áp dụng định nghĩa chuẩn cho 3 mức (Low / Medium / High) kèm một câu giải thích lý do cho mỗi sự kiện bị gắn cờ. |

## Phần 3: Đánh giá & Bài học Rút ra
- **Tác động của việc Lập kế hoạch trước:** Việc lập kế hoạch giúp tôi chuyển trọng tâm từ "làm sao cho code chạy" sang xác định rõ đầu vào, logic xử lý và đầu ra mong đợi. Quá trình này làm lộ ra nhiều trường hợp biên quan trọng như cách xử lý log thiếu dữ liệu, chuẩn hóa thang đo mức độ nghiêm trọng và loại bỏ các tính năng giao diện thừa.
- **Giá trị của việc phát hiện điểm yếu sớm:** Điểm yếu lớn nhất tôi phát hiện là nguy cơ ứng dụng gắn nhầm đăng nhập quản trị bình thường hoặc log lỗi thành mối đe dọa nghiêm trọng (false positives). Phát hiện sớm ở bước lập kế hoạch giúp tôi chỉ mất vài giây để thêm quy tắc vào prompt, thay vì tốn nhiều thời gian gỡ lỗi và sửa lại logic sau khi ứng dụng đã được xây dựng.
