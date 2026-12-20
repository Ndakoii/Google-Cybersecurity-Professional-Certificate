# Build with AI: A Shareable App (Threat Assessment App)
- **Course:** Course 8 — Put It to Work: Prepare for Cybersecurity Jobs (AI for App Deployment)
- **Date:** December 20, 2026
- **Tools Used:** Google AI Studio (Build Mode, Share/Publish Controls), Deployment Checklist, Google Antigravity (Next-Stage Local Workflow)
- **Focus Areas:** User-Centered Deployment, Onboarding UX, Access Control (Share vs. Publish), First-Time User Testing, Operational Maintenance
- **Language:** English (Primary) | Vietnamese Translation Below
- **Status:** Completed

## Overview
This portfolio artifact documents the third and final stage of the Vibe Coding workflow (**Plan → Debug → Deploy**) for the AI-powered **Threat Assessment App**. Moving beyond a working debugged tool, this phase focuses on preparing the application for first-time users, verifying playbook accuracy from an external user's perspective, selecting safe access permissions, and establishing habits to keep the deployed tool accurate over time.

## Part 1: Preparing the App for First-Time Users

| Deployment Move | What Changed | Purpose / User Benefit |
| :--- | :--- | :--- |
| **Add a Welcome Message** | Added a concise onboarding banner explaining the app's purpose (triaging potential threats), required input (sign-in and access logs), and expected output (severity-sorted report with escalation guidance). | Allows any analyst to start using the app immediately without needing a verbal walkthrough. |
| **Tailor Experience to Users** | Added a dedicated **Triage Summary** panel at the top displaying total events analyzed, count by severity (High / Medium / Low / Needs Review), and plain-language labels instead of internal jargon. | Helps security analysts spot urgent incidents in seconds during high-pressure shifts. |
| **Cut What Users Don't Need** | Removed leftover sample/test log buttons, placeholder text, technical debug output, and unnecessary edit/settings controls from the user-facing view. | Keeps the screen focused, reduces misclicks, and prevents users from mistaking test data for real alerts. |

## Part 2: First-Time User Testing & Playbook Verification
Before sharing the app, I retested the entire workflow as a first-time user rather than as its builder:
- **End-to-End Task Flow:** Opened the app fresh, read the welcome banner, pasted realistic sign-in logs, ran analysis, and reviewed the triage summary and detailed table.
- **UI & Changed Components:** Verified the welcome banner rendered cleanly, plain-language labels matched the results, and no leftover build/debug buttons remained visible.
- **Playbook Grounding Check:** Cross-checked flagged severity levels (e.g., repeated failed admin logins, impossible travel) against the reference escalation playbook to confirm outputs sourced directly from the document instead of stale test data.

## Part 3: Safe Sharing & Access Control (Share vs. Publish)

| Option | Who Can Access | Best Use Case | Security Assessment |
| :--- | :--- | :--- | :--- |
| **Share (Selected)** | Only specific invited users with assigned roles (e.g., **Viewer** — view/run only, no editing). | Internal cybersecurity workflows handling sensitive sign-in/access logs or private playbooks. | **Recommended for work:** Prevents unauthorized exposure and protects internal operational rules. |
| **Publish** | Anyone on the internet with the link (deploys to Google Cloud; free for the first two published apps per course guidelines). | Public portfolio demos using **synthetic/sanitized sample data** only. | **Caution:** Never publish real company logs, credentials, or internal escalation policies publicly. |

- **Soft Launch Strategy:** Share the app first with **one trusted peer** as a Viewer to collect feedback on confusing labels, missing guidance, or edge-case behavior before rolling it out to a broader team.

## Part 4: Ongoing Maintenance & Next Step
To keep the deployed app useful after launch:
1. **Learn from Real Use:** Observe where analysts hesitate or ask follow-up questions, then cycle those notes back through **Plan → Test & Debug → Deploy**.
2. **Keep Reference Data Current:** Update the uploaded escalation playbook whenever organizational policies or severity thresholds change.
3. **Transition to Local Development:** As noted in the course, exporting or building the standalone lightweight web app locally with **Google Antigravity** enables faster iteration, version control in Git, and a live runnable portfolio demo.

## Part 5: Final Reflection
- **Gap Between Building and Sharing:** Testing as a first-time user revealed that details that felt obvious to me as the builder—such as the expected log format, what each severity badge meant, and why leftover test buttons were still visible—were unclear to someone opening the app for the first time. Sharing requires clear onboarding instructions, uncluttered views, plain-language labels, and careful access control so users do not get confused or accidentally alter the tool.
- **How This Changes Future Design from Day 1:** Going forward, I will design apps with the end user in mind from Day 1 rather than treating usability and deployment as final-step polish. I will include a welcome message, plain-language labels, and a clean separation between debug tools and the user-facing view right inside my initial planning prompt, and plan access permissions early (defaulting to private "Share" access for internal security tools).

---

# 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)
# Xây dựng với AI: Ứng dụng Sẵn sàng Chia sẻ (Ứng dụng Đánh giá Mối đe dọa)
- **Khóa học:** Course 8 — Put It to Work: Prepare for Cybersecurity Jobs (AI trong Triển khai Ứng dụng)
- **Ngày thực hiện:** 20/12/2026
- **Công cụ sử dụng:** Google AI Studio (Build Mode, Share/Publish Controls), Danh sách Kiểm tra Triển khai (Deployment Checklist), Google Antigravity
- **Trọng tâm:** Triển khai Hướng Người dùng, Trải nghiệm Mở đầu (Onboarding UX), Kiểm soát Truy cập (Share vs. Publish), Kiểm thử Dưới Góc nhìn Người dùng Mới, Bảo trì Vận hành
- **Trạng thái:** Hoàn thành

## Tổng quan (Overview)
Tài liệu portfolio này ghi lại giai đoạn thứ ba và cũng là giai đoạn cuối cùng trong quy trình Vibe Coding (**Lập kế hoạch → Gỡ lỗi → Triển khai**) cho **Ứng dụng Đánh giá Mối đe dọa (Threat Assessment App)**. Không dừng lại ở một công cụ chạy được sau khi gỡ lỗi, bước này tập trung chuẩn bị giao diện cho người dùng lần đầu, xác minh lại độ chính xác so với cẩm nang ứng phó (playbook), thiết lập quyền truy cập an toàn và xây dựng thói quen duy trì ứng dụng lâu dài.

## Phần 1: Chuẩn bị Ứng dụng cho Người dùng Lần đầu

| Thao tác Triển khai | Nội dung Thay đổi | Mục đích / Lợi ích cho Người dùng |
| :--- | :--- | :--- |
| **Thêm Lời chào Hướng dẫn (Welcome Message)** | Thêm biểu ngữ hướng dẫn ngắn gọn nêu rõ mục đích ứng dụng (phân loại mối đe dọa tiềm ẩn), dữ liệu đầu vào cần cung cấp (nhật ký đăng nhập/truy cập) và kết quả đầu ra mong đợi (báo cáo kèm mức độ nghiêm trọng và hướng dẫn chuyển cấp). | Giúp chuyên viên mới có thể sử dụng ứng dụng ngay lập tức mà không cần hướng dẫn trực tiếp. |
| **Tối ưu Trải nghiệm Người dùng** | Bổ sung bảng **Triage Summary** ở đầu trang thống kê tổng số sự kiện, số lượng theo từng mức độ (High / Medium / Low / Needs Review) và dùng nhãn ngôn ngữ dễ hiểu thay cho thuật ngữ nội bộ. | Hỗ trợ chuyên viên an ninh mạng nhận diện sự cố khẩn cấp chỉ trong vài giây. |
| **Cắt bỏ Thành phần Thừa** | Ẩn/xóa các nút dữ liệu mẫu thử nghiệm, văn bản giữ chỗ (placeholder), log gỡ lỗi kỹ thuật và các nút chỉnh sửa/cài đặt không cần thiết khỏi giao diện người dùng. | Giữ màn hình gọn gàng, giảm thao tác nhầm và tránh việc người dùng nhầm dữ liệu test với cảnh báo thực tế. |

## Phần 2: Kiểm thử Dưới Góc nhìn Người dùng Mới & Xác minh Playbook
Trước khi chia sẻ, tôi chạy lại toàn bộ quy trình dưới vai trò một người mới mở ứng dụng lần đầu:
- **Luồng Tác vụ Đầu–Cuối:** Mở mới ứng dụng, đọc hướng dẫn, dán log đăng nhập thực tế, chạy phân tích và kiểm tra bảng tóm tắt lẫn bảng chi tiết.
- **Giao diện & Thành phần Đã Sửa:** Xác nhận banner hướng dẫn hiển thị rõ ràng, nhãn dễ hiểu khớp với kết quả và không còn nút debug/test thừa.
- **Đối chiếu Playbook:** Kiểm tra chéo mức độ nghiêm trọng (như đăng nhập quản trị sai nhiều lần, đăng nhập bất khả thi) với tài liệu escalation playbook để chắc chắn kết quả trích xuất đúng nguồn tham chiếu, không dựa vào dữ liệu mẫu cũ.

## Phần 3: Chia sẻ An toàn & Kiểm soát Truy cập (Share vs. Publish)

| Tùy chọn | Đối tượng Truy cập | Trường hợp Sử dụng Phù hợp | Đánh giá Bảo mật |
| :--- | :--- | :--- | :--- |
| **Share (Đã chọn)** | Chỉ những người được mời cụ thể với quyền hạn định sẵn (ví dụ: **Viewer** — chỉ xem/sử dụng, không chỉnh sửa). | Quy trình an ninh mạng nội bộ xử lý log đăng nhập nhạy cảm hoặc playbook riêng của tổ chức. | **Khuyến nghị cho công việc:** Ngăn rò rỉ dữ liệu ra ngoài và bảo vệ quy tắc vận hành nội bộ. |
| **Publish** | Bất kỳ ai trên internet có đường liên kết (triển khai lên Google Cloud; miễn phí 2 ứng dụng đầu tiên theo tài liệu khóa học). | Bản demo portfolio công khai chỉ sử dụng **dữ liệu mẫu giả lập đã làm sạch**. | **Cảnh báo:** Tuyệt đối không công khai log thật, thông tin đăng nhập hay chính sách ứng phó nội bộ. |

- **Chiến lược Ra mắt Thử (Soft Launch):** Chia sẻ trước cho **một đồng nghiệp tin cậy** với quyền Viewer để ghi nhận góp ý về nhãn khó hiểu, hướng dẫn thiếu hoặc trường hợp biên trước khi mở rộng cho toàn nhóm.

## Phần 4: Bảo trì Dài hạn & Bước Tiếp theo
Để ứng dụng tiếp tục hữu ích sau khi triển khai:
1. **Học từ Thực tế Sử dụng:** Ghi nhận những điểm người dùng còn lúng túng để đưa ngược lại chu trình **Plan → Test & Debug → Deploy**.
2. **Cập nhật Dữ liệu Tham chiếu:** Thường xuyên thay mới tài liệu escalation playbook mỗi khi chính sách bảo mật hoặc ngưỡng cảnh báo của tổ chức thay đổi.
3. **Chuyển sang Phát triển Cục bộ:** Như gợi ý của khóa học, đưa dự án sang môi trường cục bộ bằng **Google Antigravity** giúp lặp nhanh hơn, quản lý phiên bản bằng Git và xây dựng bản web demo chạy thực tế ngay trong repo portfolio.

## Phần 5: Đánh giá & Bài học Rút ra
- **Khoảng cách giữa Xây dựng và Chia sẻ:** Khi tự kiểm thử như người dùng mới, tôi nhận ra nhiều chi tiết vốn hiển nhiên với người tạo (định dạng log mong đợi, ý nghĩa từng nhãn mức độ nghiêm trọng, sự xuất hiện của các nút test cũ) lại gây bối rối cho người lần đầu mở ứng dụng. Chia sẻ đòi hỏi hướng dẫn mở đầu rõ ràng, giao diện tinh gọn, ngôn ngữ dễ hiểu và phân quyền chặt chẽ.
- **Thay đổi Tư duy Thiết kế từ Ngày đầu:** Trong các dự án tới, tôi sẽ đặt người dùng cuối làm trọng tâm ngay từ ngày đầu thay vì đợi đến bước cuối mới chỉnh giao diện. Tôi sẽ đưa yêu cầu về lời chào hướng dẫn, nhãn dễ hiểu, tách biệt công cụ debug khỏi giao diện người dùng và chiến lược phân quyền (mặc định chọn "Share" nội bộ cho công cụ bảo mật) ngay trong prompt lập kế hoạch ban đầu.
