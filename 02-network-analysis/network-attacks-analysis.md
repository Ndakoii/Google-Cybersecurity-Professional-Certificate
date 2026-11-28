# Network Attack Analysis — Travel Agency SYN Flood (DoS)

**Course:** Course 3 — *Connect and Protect: Networks and Network Security* (Module 3, Activity 2)  
**Focus Areas:** Packet Sniffer Analysis (Wireshark), TCP SYN Flood (DoS), IP Spoofing Risk, DDoS Mitigation  
**Language:** English (Primary) | Vietnamese Translation Below  
**Status:** `Completed`  

---

## 1. Executive Summary

This incident report investigates a web service outage at a **Travel Agency** after automated monitoring triggered a web server failure alert and both employees and customers experienced `connection timeout` errors when accessing the agency's tour promotions page. Deep packet inspection of Wireshark TCP/HTTP capture logs identified an abnormal flood of **TCP SYN** packets transmitted rapidly from an unknown source IP address, overwhelming the web server's connection queue and preventing legitimate traffic from completing handshakes. The event is classified as a **TCP SYN Flood Denial of Service (DoS)** attack. While immediate containment requires taking the server offline briefly to recover and blocking the offending IP at the firewall, management must be warned that attackers frequently use **IP Spoofing** to evade static IP rules. Sustainable remediation therefore requires enabling **SYN Cookies**, configuring **Rate Limiting**, and deploying a **WAF / DDoS Mitigation / Reverse Proxy** layer.

* **Affected Asset:** Travel Agency Web Server (Tour Promotions Portal)
* **Incident Symptoms:** Monitoring alert + `connection timeout` errors for employees and customers
* **Attack Classification:** **TCP SYN Flood (Denial of Service — DoS)**
* **Primary CIA Impact:** **Availability**

---

## 2. Scenario & Scope

### 2.1 Incident Overview
* **Target Organization:** Travel Agency
* **Initial Detection:** Infrastructure monitoring alerted on web server unresponsiveness while staff and customers simultaneously reported `connection timeout` errors on the tour promotions page.
* **Business Impact:** Travel agents could not look up tour packages for clients and customers could not browse or book promotional offers, halting core revenue operations.

### 2.2 Investigation Scope
* Analyze Wireshark TCP/HTTP packet sniffer logs from the outage timeframe.
* Identify transport-layer anomalies responsible for exhausting web server availability.
* Deliver tactical containment actions and long-term architectural defenses accounting for **IP Spoofing** evasion techniques.

---

## 3. Methodology & Tools

* **Packet Sniffer & Log Inspection:** Wireshark (TCP/HTTP traffic filtering and flag inspection)
* **Protocol Mechanics Evaluated:** TCP 3-Way Handshake (`SYN` → `SYN-ACK` → `ACK`) and half-open (`SYN_RCVD`) connection queue exhaustion
* **Defensive Controls Evaluated:** Perimeter Firewall / NGFW Rate Limiting, OS/Load-Balancer SYN Cookies, Web Application Firewall (WAF), Reverse Proxy, Cloud DDoS Mitigation

---

## 4. Technical Findings & Analysis

### 4.1 Traffic Analysis & Attack Identification
* **Wireshark TCP/HTTP Capture Observations:**
  * Legitimate client connections follow the standard TCP 3-way handshake (`SYN` → `SYN-ACK` → `ACK`) before exchanging HTTP/HTTPS application data.
  * During the outage, packet sniffer logs captured a massive volume of unsolicited **TCP `SYN`** packets hitting the web server from a single unknown external IP address without completing the handshake (`ACK` absent).
* **Attack Identification — TCP SYN Flood (DoS):**
  * Each incoming `SYN` packet forced the web server to allocate state memory in its finite half-open connection backlog (`SYN_RCVD`) and wait for a final `ACK` that never arrived.
  * Once the connection queue reached saturation, all legitimate `SYN` requests from employees and customers were dropped or ignored, causing widespread `connection timeout` errors.

### 4.2 Business & Operational Impact
* **Web Server Exhaustion:** Complete saturation of TCP connection capacity rendered the promotional web application unavailable.
* **Operational Disruption:** Employees were locked out of tour package lookup tools and external customers were blocked from viewing promotional offerings, causing direct financial and reputational harm.

### 4.3 Security Risk Warning: IP Spoofing Evasion
* Although blocking the observed unknown IP address on the perimeter firewall halts a single-source flood, **static IP blocking is insufficient against adaptive attackers**.
* Adversaries commonly leverage **IP Spoofing**—forging arbitrary or randomized source IP addresses in the IP headers of `SYN` packets—allowing ongoing flood traffic to bypass static IP blocklists effortlessly and complicating attribution.

---

## 5. Remediation & Recommendations

### 5.1 Immediate Containment
1. **Temporary Offline Recovery:** Take the web server briefly offline (or flush half-open socket queues) so connection tables recover cleanly.
2. **Firewall Source IP Block:** Apply an immediate perimeter firewall rule blocking the identified unknown source IP while monitoring closely for spoofed/rotating source addresses.

### 5.2 Long-Term Sustainable Defenses

| Priority | Defensive Measure | Mechanism & Protection Against SYN Flood / IP Spoofing |
| :--- | :--- | :--- |
| **P1 — Short-Term** | **Enable TCP SYN Cookies** on the web server OS / load balancer | Eliminates half-open backlog memory exhaustion by cryptographically encoding connection state in the initial TCP sequence number until a valid `ACK` arrives. |
| **P1 — Short-Term** | **Configure Firewall / NGFW Rate Limiting** | Caps `SYN` packet rates and concurrent half-open sessions per source/interface, dropping excessive flood packets before they reach the origin web server. |
| **P2 — Strategic** | **Deploy a WAF / DDoS Mitigation Service / Reverse Proxy** | Absorbs volumetric and protocol-level floods at resilient edge nodes, performs full TCP handshake validation before forwarding traffic, and hides the origin server IP. |
| **P2 — Strategic** | **Tune SIEM Alerting & Anti-Spoofing Controls** | Alerts SOC analysts on abnormal `SYN`/`SYN-ACK` ratios and enforces ingress/egress filtering (uRPF / BCP 38) where supported. |

---

## 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)

### 1. Tóm tắt điều hành (Executive Summary)

Báo cáo sự cố này phân tích vụ gián đoạn dịch vụ máy chủ web tại một **công ty du lịch (Travel Agency)** sau khi hệ thống giám sát phát cảnh báo lỗi web server, đồng thời nhân viên và khách hàng đều gặp lỗi `connection timeout` khi truy cập trang khuyến mãi tour du lịch. Qua phân tích chuyên sâu log gói tin TCP/HTTP bằng trình bắt gói tin Wireshark, nhóm điều tra phát hiện một lượng lớn gói tin **TCP SYN** bất thường được gửi dồn dập từ một địa chỉ IP lạ, làm quá tải hàng đợi kết nối của máy chủ web và khiến các phiên truy cập hợp lệ không thể hoàn tất bắt tay kết nối. Sự cố được xác định là cuộc tấn công từ chối dịch vụ **TCP SYN Flood (Denial of Service — DoS)**. Dù biện pháp xử lý tức thời là tạm đưa máy chủ offline để phục hồi và chặn IP nguồn trên tường lửa, ban quản lý cần được cảnh báo rằng kẻ tấn công có thể sử dụng kỹ thuật **IP Spoofing (giả mạo IP)** để vượt qua quy tắc chặn IP tĩnh. Do đó, các giải pháp bền vững cần triển khai gồm bật **SYN Cookies**, cấu hình **Rate Limiting** và sử dụng **WAF / DDoS Mitigation / Reverse Proxy**.

* **Tài sản bị ảnh hưởng:** Máy chủ web của Công ty Du lịch (Cổng khuyến mãi tour)
* **Triệu chứng sự cố:** Cảnh báo từ hệ thống giám sát + lỗi `connection timeout` đối với nhân viên và khách hàng
* **Phân loại tấn công:** **TCP SYN Flood (Denial of Service — DoS)**
* **Tác động CIA chính:** **Tính sẵn sàng (Availability)**

---

### 2. Kịch bản & Phạm vi (Scenario & Scope)

#### 2.1 Tổng quan sự cố
* **Tổ chức mục tiêu:** Công ty Du lịch (Travel Agency)
* **Phát hiện ban đầu:** Hệ thống giám sát hạ tầng phát cảnh báo sự cố máy chủ web, cùng thời điểm nhân viên nội bộ và khách hàng gặp lỗi `connection timeout` khi truy cập trang khuyến mãi tour.
* **Tác động nghiệp vụ:** Nhân viên không thể tra cứu thông tin gói tour cho khách và người dùng trực tuyến không thể xem hoặc đặt tour khuyến mãi, gây gián đoạn trực tiếp hoạt động kinh doanh.

#### 2.2 Phạm vi điều tra
* Phân tích log TCP/HTTP thu được từ công cụ bắt gói tin (`Wireshark`) trong khung thời gian xảy ra sự cố.
* Xác định bất thường ở tầng Giao vận (Transport Layer) làm cạn kiệt tài nguyên phục vụ của máy chủ web.
* Đề xuất biện pháp ứng phó khẩn cấp và giải pháp phòng thủ lâu dài trước nguy cơ kẻ tấn công sử dụng **IP Spoofing**.

---

### 3. Phương pháp & Công cụ sử dụng (Methodology & Tools)

* **Công cụ bắt & kiểm tra gói tin:** Wireshark (lọc lưu lượng TCP/HTTP và kiểm tra các cờ TCP)
* **Cơ chế giao thức phân tích:** Quá trình bắt tay 3 bước TCP (`SYN` → `SYN-ACK` → `ACK`) và cơ chế làm tràn hàng đợi kết nối bán mở (`SYN_RCVD`)
* **Biện pháp phòng thủ đánh giá:** Giới hạn tốc độ trên Firewall/NGFW, SYN Cookies, Tường lửa ứng dụng web (WAF), Reverse Proxy và giải pháp chống DDoS.

---

### 4. Kết quả phân tích kỹ thuật (Technical Findings & Analysis)

#### 4.1 Phân tích lưu lượng & Nhận diện tấn công
* **Quan sát từ log Wireshark (TCP/HTTP):**
  * Các kết nối hợp lệ tuân theo quy trình bắt tay 3 bước TCP (`SYN` → `SYN-ACK` → `ACK`) trước khi truyền dữ liệu HTTP/HTTPS.
  * Trong thời gian xảy ra sự cố, log bắt gói tin ghi nhận một lượng lớn gói **TCP `SYN`** gửi liên tục với tốc độ cao tới máy chủ web từ một địa chỉ IP lạ mà không hoàn tất bước xác nhận `ACK`.
* **Xác định hình thức tấn công — TCP SYN Flood (DoS):**
  * Mỗi gói `SYN` buộc máy chủ web phải cấp phát bộ nhớ trạng thái trong hàng đợi kết nối bán mở (`SYN_RCVD`) để chờ gói `ACK` cuối cùng vốn không bao giờ được gửi tới.
  * Khi hàng đợi bị lấp đầy, mọi yêu cầu `SYN` hợp lệ từ nhân viên và khách hàng đều bị loại bỏ hoặc không được phản hồi, dẫn tới lỗi `connection timeout`.

#### 4.2 Tác động tới hệ thống & kinh doanh
* **Cạn kiệt tài nguyên máy chủ web:** Dung lượng xử lý kết nối TCP của máy chủ bị chiếm dụng hoàn toàn, làm tê liệt trang web khuyến mãi.
* **Gián đoạn vận hành:** Nhân viên không thể tra cứu gói du lịch phục vụ khách, còn khách hàng không thể truy cập dịch vụ trực tuyến, gây thiệt hại doanh thu và uy tín doanh nghiệp.

#### 4.3 Cảnh báo rủi ro: Kỹ thuật giả mạo IP (IP Spoofing)
* Dù việc chặn địa chỉ IP lạ trên tường lửa có thể ngăn chặn tức thời cuộc tấn công xuất phát từ một nguồn cố định, **việc chặn IP tĩnh không phải là giải pháp triệt để**.
* Kẻ tấn công thường kết hợp **IP Spoofing** — giả mạo hàng loạt địa chỉ IP nguồn ngẫu nhiên trong phần header của gói `SYN` — giúp lưu lượng tấn công dễ dàng vượt qua danh sách chặn IP tĩnh và gây khó khăn cho công tác truy vết.

---

### 5. Khuyến nghị & Biện pháp khắc phục (Remediation & Recommendations)

#### 5.1 Biện pháp xử lý tức thời
1. **Tạm thời đưa máy chủ offline để phục hồi:** Ngắt kết nối tạm thời hoặc giải phóng hàng đợi socket bán mở để máy chủ khôi phục trạng thái ổn định.
2. **Chặn IP nguồn trên tường lửa:** Thiết lập quy tắc chặn ngay địa chỉ IP lạ vừa phát hiện tại tường lửa biên, đồng thời tiếp tục theo dõi phòng trường hợp xuất hiện IP giả mạo mới.

#### 5.2 Giải pháp phòng thủ bền vững lâu dài

| Ưu tiên | Biện pháp bảo mật | Cơ chế bảo vệ trước SYN Flood & IP Spoofing |
| :--- | :--- | :--- |
| **P1 — Ngắn hạn** | **Bật tính năng TCP SYN Cookies** trên hệ điều hành web server / bộ cân bằng tải | Ngăn cạn kiệt bộ nhớ hàng đợi bằng cách mã hóa trạng thái kết nối vào số thứ tự TCP (sequence number) và chỉ cấp phát tài nguyên khi nhận được `ACK` hợp lệ. |
| **P1 — Ngắn hạn** | **Cấu hình Rate Limiting** trên Firewall / NGFW | Giới hạn số lượng gói `SYN` mỗi giây và ngưỡng kết nối bán mở, tự động loại bỏ lưu lượng vượt ngưỡng trước khi đi tới máy chủ web. |
| **P2 — Chiến lược** | **Triển khai WAF / Dịch vụ chống DDoS / Reverse Proxy** | Hấp thụ lưu lượng tấn công ở lớp biên (edge), xác thực hoàn tất bắt tay TCP thay cho máy chủ gốc và che giấu IP thật của web server. |
| **P2 — Chiến lược** | **Tinh chỉnh cảnh báo SIEM & Kiểm soát chống Spoofing** | Cảnh báo sớm cho SOC khi tỷ lệ `SYN`/`SYN-ACK` tăng đột biến và áp dụng lọc gói giả mạo (uRPF / BCP 38) tại hạ tầng mạng phù hợp. |
