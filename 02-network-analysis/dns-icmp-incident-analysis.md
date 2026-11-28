# Network Layer Incident Analysis — `www.yummyrecipesforme.com` (`tcpdump`)

**Course:** Course 3 — *Connect and Protect: Networks and Network Security* (Module 3, Activity 1)  
**Focus Areas:** `tcpdump` Packet Inspection, DNS over UDP, ICMP Diagnostics  
**Language:** English (Primary) | Vietnamese Translation Below  
**Status:** `Completed`  

---

## 1. Executive Summary

This report documents a network-layer incident investigation triggered when customers and security analysts encountered `"destination port unreachable"` errors while trying to access `www.yummyrecipesforme.com`. Inspection of the `tcpdump` packet capture confirmed that at `13:24:32.192571`, client host `192.51.100.15` transmitted a DNS `A`-record query (Transaction ID `35084`) over **UDP port 53** to DNS server `203.0.113.2`. Instead of returning a resolved IPv4 address, `203.0.113.2` responded with an **ICMP `"udp port 53 unreachable"`** error packet, repeated three times. Because the DNS service on `203.0.113.2` was not listening on UDP port `53` (due to a stopped service or firewall block), domain name resolution failed before the browser could establish an HTTPS connection to the web server.

* **Target Domain:** `www.yummyrecipesforme.com`
* **Client IP:** `192.51.100.15`
* **DNS Server IP:** `203.0.113.2` (UDP Port `53`)
* **Observed Protocols:** `DNS`, `UDP`, `ICMP`
* **Root Cause:** DNS daemon on `203.0.113.2` is not accepting traffic on UDP port `53` (service stopped or blocked by firewall rules).

---

## 2. Scenario & Scope

### 2.1 Incident Overview
* **Reported Symptom:** Both external customers and analysts received `"destination port unreachable"` errors when attempting to reach `www.yummyrecipesforme.com`.
* **Communication Path:** `192.51.100.15` (Client) ↔ `203.0.113.2` (DNS Server)
* **Scope of Investigation:**
  * Examine `tcpdump` packet capture logs recorded at `13:24:32.192571`
  * Trace outbound DNS query behavior (`UDP/53`) and inbound error diagnostics (`ICMP`)
  * Identify why browser connectivity failed before reaching the HTTPS web server

---

## 3. Methodology & Tools

* **Packet Capture & Inspection Tool:** `tcpdump`
* **Protocol Analysis:**
  * **DNS (Domain Name System):** Resolves human-readable FQDNs (`www.yummyrecipesforme.com`) into IPv4 addresses (`A` records).
  * **UDP (User Datagram Protocol):** Connectionless Transport-layer (Layer 4) protocol carrying DNS queries on destination port `53`.
  * **ICMP (Internet Control Message Protocol):** Network-layer (Layer 3) control protocol signaling delivery errors—specifically **ICMP Type 3 (Destination Unreachable), Code 3 (Port Unreachable)** when no socket is listening on the requested UDP port.
* **Verification Tools:** `nslookup`, `dig`, DNS daemon & firewall inspection commands.

---

## 4. Technical Findings & Analysis

### 4.1 `tcpdump` Log Evidence

```text
13:24:32.192571 IP 192.51.100.15.<ephemeral_port> > 203.0.113.2.53: 35084+ A? www.yummyrecipesforme.com.
13:24:32.xxxxxx IP 203.0.113.2 > 192.51.100.15: ICMP 203.0.113.2 udp port 53 unreachable  (repeated 3 times)
```

### 4.2 Packet-by-Packet Breakdown

| Step | Timestamp | Source IP | Destination IP : Port | Protocol | Packet Details | Technical Interpretation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `13:24:32.192571` | `192.51.100.15` | `203.0.113.2:53` | `UDP / DNS` | Query ID `35084`, `A? www.yummyrecipesforme.com.` | Client queries the DNS server for the IPv4 `A` record of `www.yummyrecipesforme.com`. |
| 2 | Immediately following query | `203.0.113.2` | `192.51.100.15` | `ICMP` | `udp port 53 unreachable` (Type 3, Code 3; ×3) | DNS server is reachable at IP level (Layer 3), but rejects the UDP datagram because UDP port `53` is closed or blocked. Three consecutive ICMP error packets confirm repeated resolution retries failed. |

### 4.3 Root Cause Analysis
1. **Layer 3 Routing Operational:** Direct ICMP responses from `203.0.113.2` back to `192.51.100.15` prove basic IP network reachability exists.
2. **UDP Port 53 Failure:** The repeated **ICMP `"udp port 53 unreachable"`** (Type 3, Code 3) messages establish that the DNS service on `203.0.113.2` is not listening on UDP port `53`—either because the DNS daemon stopped/crashed or a firewall rule is actively rejecting inbound UDP/53 packets.
3. **Pre-HTTPS Failure:** Because DNS resolution never returned an IPv4 address for `www.yummyrecipesforme.com`, the client browser could not open a TCP/TLS connection on port `443` (HTTPS) to the destination web server.

---

## 5. Remediation & Recommendations

| Priority | Action Item | Verification Command / Expected Outcome |
| :--- | :--- | :--- |
| **P1 — Immediate** | **Check and restart the DNS service** on `203.0.113.2` (e.g., `systemctl status named` / `bind9`) and verify UDP/TCP port `53` is actively listening. | `ss -ulnp \| grep :53` confirms an active DNS listener bound to port `53`. |
| **P1 — Immediate** | **Inspect and allow UDP port 53 in firewall rules** protecting `203.0.113.2` for authorized client traffic (`192.51.100.15`). | Removes firewall rejection causing `ICMP udp port 53 unreachable`. |
| **P1 — Immediate** | **Verify domain resolution** directly from client hosts against `203.0.113.2`. | `nslookup www.yummyrecipesforme.com 203.0.113.2` or `dig @203.0.113.2 www.yummyrecipesforme.com A` returns a valid IPv4 address and restores HTTPS access. |
| **P2 — Long-Term** | **Deploy redundant secondary DNS resolvers** and configure SIEM alerts on `ICMP Type 3 Code 3` surges targeting critical ports. | Eliminates single-point-of-failure DNS outages and shortens Mean Time to Detect (MTTD). |

---

## 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)

### 1. Tóm tắt điều hành (Executive Summary)

Báo cáo này ghi lại quá trình điều tra sự cố tầng mạng khi khách hàng và chuyên viên phân tích gặp thông báo lỗi `"destination port unreachable"` trong lúc truy cập website `www.yummyrecipesforme.com`. Kết quả phân tích bản ghi gói tin `tcpdump` cho thấy vào lúc `13:24:32.192571`, máy khách (`192.51.100.15`) đã gửi truy vấn DNS bản ghi `A` (Query ID `35084`) qua giao thức **UDP trên port 53** đến máy chủ DNS (`203.0.113.2`). Thay vì nhận được địa chỉ IPv4 phản hồi, máy chủ DNS trả về gói lỗi **ICMP `"udp port 53 unreachable"`** lặp lại 3 lần liên tiếp. Do dịch vụ DNS trên `203.0.113.2` không lắng nghe trên UDP port `53` (vì dịch vụ bị dừng hoặc bị tường lửa chặn), quá trình phân giải tên miền đã thất bại trước khi trình duyệt kịp thiết lập kết nối HTTPS tới máy chủ web.

* **Tên miền mục tiêu:** `www.yummyrecipesforme.com`
* **IP máy khách (Client):** `192.51.100.15`
* **IP máy chủ DNS:** `203.0.113.2` (UDP Port `53`)
* **Các giao thức ghi nhận:** `DNS`, `UDP`, `ICMP`
* **Nguyên nhân gốc rễ:** Dịch vụ DNS trên `203.0.113.2` không lắng nghe trên UDP port `53` (dịch vụ ngừng hoạt động hoặc bị tường lửa chặn).

---

### 2. Kịch bản & Phạm vi (Scenario & Scope)

#### 2.1 Tổng quan sự cố
* **Triệu chứng ghi nhận:** Khách hàng và chuyên viên phân tích gặp lỗi `"destination port unreachable"` khi truy cập `www.yummyrecipesforme.com`.
* **Luồng giao tiếp ảnh hưởng:** `192.51.100.15` (Máy khách) ↔ `203.0.113.2` (Máy chủ DNS)
* **Phạm vi điều tra:**
  * Phân tích log bắt gói tin `tcpdump` tại thời điểm `13:24:32.192571`.
  * Truy vết truy vấn DNS gửi đi (`UDP/53`) và gói tin báo lỗi trả về (`ICMP`).
  * Xác định điểm nghẽn khiến kết nối trình duyệt thất bại trước giai đoạn HTTPS.

---

### 3. Phương pháp & Công cụ sử dụng (Methodology & Tools)

* **Công cụ bắt & phân tích gói tin:** `tcpdump`
* **Phân tích giao thức:**
  * **DNS (Domain Name System):** Giao thức phân giải tên miền (`www.yummyrecipesforme.com`) thành địa chỉ IPv4 (bản ghi `A`).
  * **UDP (User Datagram Protocol):** Giao thức tầng Giao vận (Layer 4) phi kết nối mang gói truy vấn DNS tới cổng đích `53`.
  * **ICMP (Internet Control Message Protocol):** Giao thức tầng Mạng (Layer 3) dùng để báo lỗi truyền tải — cụ thể là **ICMP Type 3 (Destination Unreachable), Code 3 (Port Unreachable)** khi không có tiến trình nào lắng nghe tại cổng UDP được yêu cầu.
* **Công cụ xác minh:** `nslookup`, `dig`, lệnh kiểm tra dịch vụ DNS và cấu hình tường lửa.

---

### 4. Kết quả phân tích kỹ thuật (Technical Findings & Analysis)

#### 4.1 Bằng chứng từ log `tcpdump`

```text
13:24:32.192571 IP 192.51.100.15.<ephemeral_port> > 203.0.113.2.53: 35084+ A? www.yummyrecipesforme.com.
13:24:32.xxxxxx IP 203.0.113.2 > 192.51.100.15: ICMP 203.0.113.2 udp port 53 unreachable  (lặp lại 3 lần)
```

#### 4.2 Phân tích chi tiết từng bước gói tin

| Bước | Thời gian | IP Nguồn | IP Đích : Port | Giao thức | Chi tiết gói tin | Diễn giải kỹ thuật |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `13:24:32.192571` | `192.51.100.15` | `203.0.113.2:53` | `UDP / DNS` | Query ID `35084`, `A? www.yummyrecipesforme.com.` | Máy khách gửi yêu cầu phân giải bản ghi `A` tới máy chủ DNS để lấy IP của `www.yummyrecipesforme.com`. |
| 2 | Ngay sau truy vấn | `203.0.113.2` | `192.51.100.15` | `ICMP` | `udp port 53 unreachable` (Type 3, Code 3; ×3 lần) | Máy chủ DNS phản hồi được ở tầng IP (Layer 3), nhưng từ chối gói UDP vì port `53` đang đóng hoặc bị chặn. Việc lặp lại 3 lần cho thấy các lần thử lại đều thất bại. |

#### 4.3 Phân tích nguyên nhân gốc rễ
1. **Định tuyến tầng Mạng (Layer 3) bình thường:** Việc máy khách nhận được phản hồi ICMP từ `203.0.113.2` chứng tỏ kết nối IP hai chiều giữa máy khách và máy chủ DNS vẫn thông suốt.
2. **Lỗi tại UDP Port 53:** Các gói **ICMP `"udp port 53 unreachable"`** khẳng định dịch vụ DNS trên `203.0.113.2` hiện không lắng nghe trên UDP port `53` — nguyên nhân do daemon DNS đã bị dừng/sập hoặc có rule tường lửa chặn và phản hồi từ chối lưu lượng UDP/53.
3. **Thất bại trước khi kết nối HTTPS:** Vì không nhận được địa chỉ IP của `www.yummyrecipesforme.com`, trình duyệt không thể thiết lập phiên TCP/TLS trên cổng `443` (HTTPS) tới máy chủ web.

---

### 5. Khuyến nghị & Biện pháp khắc phục (Remediation & Recommendations)

| Ưu tiên | Hành động khắc phục | Lệnh kiểm tra / Kết quả kỳ vọng |
| :--- | :--- | :--- |
| **P1 — Khẩn cấp** | **Kiểm tra và khởi động lại dịch vụ DNS** trên `203.0.113.2` (ví dụ `systemctl status named` / `bind9`) và đảm bảo dịch vụ đang lắng nghe trên UDP/TCP port `53`. | `ss -ulnp \| grep :53` xác nhận dịch vụ DNS đang mở và lắng nghe trên port `53`. |
| **P1 — Khẩn cấp** | **Kiểm tra và mở rule tường lửa cho UDP port 53** trên `203.0.113.2` đối với các subnet máy khách hợp lệ (`192.51.100.15`). | Loại bỏ tình trạng tường lửa từ chối gói tin gây lỗi `ICMP udp port 53 unreachable`. |
| **P1 — Khẩn cấp** | **Xác minh lại khả năng phân giải tên miền** từ phía máy khách tới `203.0.113.2`. | Chạy `nslookup www.yummyrecipesforme.com 203.0.113.2` hoặc `dig @203.0.113.2 www.yummyrecipesforme.com A` trả về đúng IPv4 và khôi phục truy cập HTTPS. |
| **P2 — Dài hạn** | **Triển khai máy chủ DNS dự phòng (Secondary DNS)** và cấu hình cảnh báo SIEM khi xuất hiện nhiều gói `ICMP Type 3 Code 3` nhắm vào các cổng trọng yếu. | Tránh gián đoạn dịch vụ do lỗi đơn điểm (SPOF) và rút ngắn thời gian phát hiện sự cố (MTTD). |
