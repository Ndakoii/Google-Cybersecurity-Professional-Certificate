# Build with AI: A Debugged App (Threat Assessment App)
- **Course:** Course 8 — Put It to Work: Prepare for Cybersecurity Jobs (AI for App Deployment)
- **Date:** December 20, 2026
- **Tools Used:** Google AI Studio (Build Mode & Version History), Troubleshooting Toolkit, Vibe Coding Debugging Workflow
- **Focus Areas:** App Testing, Bug Fixing, Guardrails & Control Instructions, Edge-Case Stress Testing, Threat Assessment Reliability
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Overview
This portfolio artifact documents the second stage of building an AI-powered **Threat Assessment App**: systematically testing, debugging, and stress-testing the initial prototype. Following a disciplined **test → fix → retest** cycle, I identified functional and visual bugs, applied targeted troubleshooting moves, introduced permanent guardrail rules, and challenged the app with edge-case inputs to ensure reliable incident triage.

## Part 1: Testing & Bug Resolution Log

| Bug / Issue Identified | Troubleshooting Move Used | Prompt / Fix Applied | Verification Result |
| :--- | :--- | :--- | :--- |
| Severity ratings (Low, Medium, High) were hard to distinguish at a glance in the results table. | **Use images / visual description** | Instructed the model to add color-coded badges (Red = High, Amber = Medium, Green = Low) with clear text labels without altering other layout elements. | Retested with sample logs; severity levels are immediately scannable. |
| App occasionally hallucinated escalation steps not present in the security playbook. | **Connect a reference document** | Grounded the app in the escalation playbook as the single source of truth and instructed it to state "Outside playbook scope — manual review required" instead of guessing. | Retested with unfamiliar log patterns; hallucinations stopped and fallback notice appeared accurately. |
| Empty or malformed log submissions caused a generic runtime error instead of a helpful message. | **Ask the model to investigate the error** | Pasted the error message from logs, asked for root-cause explanation, and added input validation with a user-friendly warning banner. | Retested with blank and corrupted input; app handled it gracefully without crashing. |

## Part 2: Permanent Guardrail Rules Added
Unlike one-time bug fixes, guardrails define how the app must behave consistently across all future inputs:
1. **Priority Sorting Rule:** Always list the **highest severity threats first** (High → Medium → Low → Needs Review) when multiple playbook conditions are triggered.
2. **No-Guessing / Grounding Rule:** Base every severity rating and recommended action strictly on the attached escalation playbook; never invent policy steps.
3. **Incomplete Data Rule:** Never auto-classify logs with missing timestamps or IP fields as "High" severity—flag them as **"Needs Review"** with a note explaining which fields are missing.

## Part 3: Stress-Testing & Edge Cases
To catch failures before real users encounter them, I deliberately tried to break the app using five stress-test scenarios:
- **Empty / Whitespace Input:** Verified the app blocks analysis and prompts the user to paste valid log data.
- **Corrupted / Unstructured Text:** Pasted random non-log text; confirmed the app flags unrecognized format instead of generating fake threat assessments.
- **Conflicting Playbook Triggers:** Submitted a log containing both a Low-severity event and a High-severity brute-force pattern; confirmed the High-severity rule took precedence at the top of the output.
- **Missing Critical Fields:** Removed IP addresses and timestamps from sample entries; verified the app labeled them "Needs Review" per the guardrail rule.
- **High-Volume Batch Input:** Pasted 20+ mixed log lines at once to verify table readability, sorting accuracy, and response stability.

## Part 4: Final Reflection
- **Most Impactful Change:** Adding a strict guardrail rule to sort flagged events by highest severity first and ground every assessment in the escalation playbook made the biggest difference. This prevented the app from hallucinating severity levels and ensured that analysts immediately see the most critical threats—such as repeated failed admin logins or impossible travel—at the top of the report during time-sensitive triage.
- **Key Lesson on Building with AI:** My approach shifted from treating the AI's first build as a finished product to following a structured **test → fix → retest** cycle, deliberately stress-testing the app with messy, incomplete, and edge-case logs. Building with AI is an iterative collaboration where the human remains the decision-maker—clear bug descriptions, explicit guardrails, and thorough edge-case testing are essential to turn a rough prototype into a reliable tool.

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Xây dựng với AI: Ứng dụng Đã Gỡ lỗi (Ứng dụng Đánh giá Mối đe dọa)
- **Khóa học:** Course 8 — Put It to Work: Prepare for Cybersecurity Jobs (AI trong Triển khai Ứng dụng)
- **Ngày thực hiện:** 20/12/2026
- **Công cụ sử dụng:** Google AI Studio (Build Mode & Version History), Bộ công cụ Gỡ lỗi (Troubleshooting Toolkit), Quy trình Gỡ lỗi Vibe Coding
- **Trọng tâm:** Kiểm thử Ứng dụng, Sửa lỗi (Debugging), Thiết lập Quy tắc Bảo vệ (Guardrails), Kiểm thử Trường hợp Biên (Stress Testing)
- **Trạng thái:** Hoàn thành

## Tổng quan (Overview)
Tài liệu portfolio này ghi lại giai đoạn thứ hai trong quá trình xây dựng **Ứng dụng Đánh giá Mối đe dọa (Threat Assessment App)**: kiểm thử có hệ thống, gỡ lỗi và kiểm thử áp lực (stress-test) đối với bản nguyên mẫu ban đầu. Tuân thủ chu trình **kiểm thử → sửa lỗi → kiểm thử lại (test → fix → retest)**, tôi đã phát hiện các lỗi chức năng và hiển thị, áp dụng các chiến lược gỡ lỗi phù hợp, bổ sung quy tắc kiểm soát vĩnh viễn (guardrails) và thử thách ứng dụng bằng các dữ liệu đầu vào bất thường.

## Phần 1: Nhật ký Kiểm thử & Sửa lỗi

| Lỗi / Vấn đề Phát hiện | Chiến lược Gỡ lỗi Áp dụng | Thay đổi / Khắc phục | Kết quả Kiểm thử lại |
| :--- | :--- | :--- | :--- |
| Các mức độ nghiêm trọng (Low, Medium, High) khó phân biệt nhanh trên bảng kết quả. | **Mô tả trực quan / hình ảnh** | Yêu cầu AI thêm nhãn màu (Đỏ = High, Vàng cam = Medium, Xanh = Low) kèm chữ rõ ràng mà không làm thay đổi các thành phần khác. | Kiểm thử lại với log mẫu; mức độ nghiêm trọng dễ quét bằng mắt ngay lập tức. |
| Ứng dụng đôi khi tự bịa ra (hallucinate) bước xử lý không có trong cẩm nang ứng phó (playbook). | **Gắn tài liệu tham chiếu** | Chỉ định playbook làm nguồn sự thật duy nhất và yêu cầu báo "Ngoài phạm vi playbook — cần xem xét thủ công" thay vì tự đoán. | Kiểm thử lại với mẫu log lạ; tình trạng ảo giác đã hết và thông báo dự phòng hoạt động chính xác. |
| Gửi dữ liệu log trống hoặc sai định dạng gây lỗi hệ thống chung chung thay vì cảnh báo thân thiện. | **Nhờ AI điều tra mã lỗi** | Dán thông báo lỗi từ log để AI giải thích nguyên nhân gốc, sau đó thêm bước kiểm tra đầu vào (input validation) kèm thông báo rõ ràng. | Kiểm thử lại với dữ liệu trống/lỗi; ứng dụng xử lý mượt mà và không bị treo. |

## Phần 2: Các Quy tắc Kiểm soát Vĩnh viễn (Guardrails)
Khác với việc sửa từng lỗi đơn lẻ, guardrails quy định cách ứng dụng phải vận hành nhất quán cho mọi dữ liệu về sau:
1. **Quy tắc Sắp xếp Ưu tiên:** Luôn hiển thị **mối đe dọa mức nghiêm trọng cao nhất lên đầu** (High → Medium → Low → Needs Review) khi nhiều điều kiện cùng được kích hoạt.
2. **Quy tắc Không Suy đoán (Grounding):** Mọi mức độ nghiêm trọng và hành động khuyến nghị phải bám sát tài liệu playbook đính kèm; tuyệt đối không tự bịa quy trình.
3. **Quy tắc Dữ liệu Thiếu:** Không tự động gắn nhãn mức "High" cho các log thiếu thời gian (timestamp) hoặc địa chỉ IP—hãy gắn nhãn **"Needs Review"** kèm ghi chú trường bị thiếu.

## Phần 3: Kiểm thử Áp lực & Trường hợp Biên (Stress-Testing)
Để phát hiện lỗi trước khi người dùng thực tế gặp phải, tôi chủ động thử làm "vỡ" ứng dụng với 5 kịch bản:
- **Đầu vào Trống / Chỉ có Khoảng trắng:** Xác nhận ứng dụng chặn phân tích và nhắc người dùng dán dữ liệu log hợp lệ.
- **Văn bản Lỗi / Không có Cấu trúc:** Dán văn bản ngẫu nhiên không phải log; xác nhận ứng dụng báo định dạng không hợp lệ thay vì tạo báo cáo giả.
- **Xung đột Điều kiện Playbook:** Nhập log vừa có sự kiện mức Low vừa có dấu hiệu dò mật khẩu (brute-force) mức High; xác nhận mức High được ưu tiên hiển thị đầu tiên.
- **Thiếu Trường Quan trọng:** Xóa địa chỉ IP và thời gian khỏi bản ghi mẫu; xác nhận ứng dụng gắn nhãn "Needs Review" đúng theo guardrail.
- **Dữ liệu Khối lượng Lớn:** Dán cùng lúc hơn 20 dòng log hỗn hợp để kiểm tra độ rõ ràng của bảng, độ chính xác khi sắp xếp và tính ổn định.

## Phần 4: Đánh giá & Bài học Rút ra
- **Thay đổi Tạo Khác biệt Lớn nhất:** Việc bổ sung guardrail bắt buộc sắp xếp sự kiện nghiêm trọng nhất lên đầu và bám sát playbook đã tạo ra bước ngoặt lớn nhất. Điều này giúp loại bỏ ảo giác của AI và đảm bảo chuyên viên nhìn thấy ngay các mối đe dọa khẩn cấp (như đăng nhập quản trị sai nhiều lần hay đăng nhập bất khả thi) ngay đầu báo cáo.
- **Bài học khi Xây dựng với AI:** Cách tiếp cận của tôi chuyển từ việc coi bản dựng đầu tiên là sản phẩm hoàn chỉnh sang tuân thủ quy trình **kiểm thử → sửa lỗi → kiểm thử lại** và chủ động kiểm thử trường hợp biên. Xây dựng với AI là sự phối hợp lặp lại mà con người luôn giữ quyền quyết định—mô tả lỗi rõ ràng, thiết lập guardrail chặt chẽ và kiểm thử kỹ lưỡng là chìa khóa biến bản mẫu thô thành công cụ đáng tin cậy.
