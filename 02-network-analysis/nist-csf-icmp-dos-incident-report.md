# NIST CSF Security Incident Report — ICMP Flood Denial of Service (DoS)

**Course:** Course 3 — *Connect and Protect: Networks and Network Security* (Module 4, Portfolio Activity)  
**Framework:** NIST Cybersecurity Framework (CSF) — *Identify, Protect, Detect, Respond, Recover*  
**Language:** English (Primary) | Vietnamese Translation Below  
**Status:** `Completed`  

---

## Organizational Context

* **Organization:** Multimedia Marketing & Design Agency (providing web design, graphic design, and social media marketing services to small-business clients).
* **Operational Dependency:** Designers, social media specialists, and web developers rely continuously on internal network connectivity, shared file/media servers, and external internet access to deliver client projects on schedule.

---

## 1. Incident Summary

The multimedia company experienced a complete internal network disruption that left internal systems unresponsive for **two hours**. Investigation confirmed that the outage was caused by an **ICMP Flood (ICMP Ping Flood) Denial of Service (DoS)** attack. An external attacker exploited an **unconfigured perimeter firewall** to flood the internal network with massive volumes of ICMP Echo Request ("ping") packets, saturating available network bandwidth and exhausting internal packet-processing resources. As a result, all legitimate internal network traffic was unable to access shared servers or network resources. The incident management team contained and mitigated the immediate event by blocking inbound ICMP traffic, temporarily shutting down non-essential network services to relieve resource contention, and restoring core business services.

* **Incident Duration:** `2 Hours`
* **Attack Vector:** `ICMP Flood (Ping Flood) — Denial of Service (DoS)`
* **Root Cause:** Unconfigured perimeter firewall permitting unrestricted inbound ICMP traffic
* **Initial Containment & Recovery:** Blocked inbound ICMP traffic, disabled non-essential services, and restored core network operations

---

## 2. Identify

* **Attack Classification:** **ICMP Flood (Ping Flood) Denial of Service (DoS) Attack** — a Layer 3 volumetric resource-exhaustion attack targeting network bandwidth and device CPU/buffers.
* **Affected Systems & Assets:**
  * **Perimeter Firewall:** Entry point lacking protective filtering rules.
  * **Internal Routers & Switches:** Network infrastructure overwhelmed by high-rate ICMP packet forwarding and processing.
  * **Internal Service Servers:** File, design-asset, and web staging servers rendered unreachable to staff.
  * **Employee Workstations:** Designer and social media marketing endpoints disconnected from internal resources and client delivery workflows.
* **Identified Vulnerabilities & Risks:**
  * **Missing ICMP Filtering Controls:** Perimeter firewall failed to drop or rate-limit unsolicited inbound ICMP Echo Requests.
  * **Lack of Baseline Configuration Governance:** Absence of standardized hardening baselines and periodic firewall configuration reviews left the perimeter exposed in an unconfigured/default state.

---

## 3. Protect

To prevent recurrence of ICMP-based volumetric floods and harden the network perimeter against future attacks, the following preventive safeguards will be implemented:

1. **Perimeter Firewall Hardening (Port & Protocol Filtering + Rate Limiting):**
   * Reconfigure the perimeter firewall with explicit allow/deny rules based on **port and protocol filtering** (default-deny inbound policy).
   * Enforce strict **rate limiting** (throttling) on permitted inbound ICMP traffic—or drop unsolicited external ICMP Echo Requests entirely—so ping traffic cannot saturate bandwidth.
2. **Source IP Address Verification (Anti-Spoofing):**
   * Enable **Source IP address verification** (ingress filtering / anti-spoofing / uRPF) on the perimeter firewall and edge routers to detect and drop ICMP packets carrying forged or invalid source IP addresses.
3. **Network Segmentation & Principle of Least Privilege:**
   * Implement **network segmentation** (VLANs and internal firewall zones) to isolate critical servers, design workstations, and public-facing assets, limiting lateral impact.
   * Apply the **Principle of Least Privilege (PoLP)** to administrative firewall/network access and service accounts.
4. **Baseline Configuration Audits & Security Awareness Training:**
   * Establish documented **known-good baseline configurations** for all firewalls and network appliances and perform recurring configuration audits.
   * Conduct regular security awareness training so employees recognize and promptly report network anomalies or social-engineering precursors.

---

## 4. Detect

To improve visibility and shrink Mean Time to Detect (MTTD) before an attack causes prolonged downtime, the agency will deploy layered monitoring and detection capabilities:

1. **Network Monitoring Software & SIEM Integration:**
   * Deploy real-time **Network Monitoring Software** integrated with a centralized **Security Information and Event Management (SIEM)** platform to establish baseline traffic profiles and trigger automated alerts on anomalous patterns (such as sudden ICMP traffic spikes from untrusted external IPs).
2. **Intrusion Detection and Prevention Systems (IDS/IPS):**
   * Operate an **IDS/IPS** at the network perimeter to perform **deep packet inspection (DPI)**, recognize known DoS/ICMP flood signatures, and automatically filter or drop malicious ICMP traffic in real time.
3. **Application & User Account Log Monitoring:**
   * Continuously audit application access logs and user authentication telemetry in the SIEM to distinguish legitimate employee traffic from unauthorized access attempts or automated attack activity.

---

## 5. Respond

### 5.1 Standardized Incident Response Playbook (Future Incidents)
1. **Containment:** Immediately isolate affected network segments if necessary and push emergency block rules on the perimeter firewall and IPS to drop malicious source IP addresses, spoofed ranges, and targeted protocols (e.g., inbound ICMP).
2. **Eradication:** Temporarily disable non-essential network services and background transfers to relieve bandwidth/CPU saturation and neutralize ongoing attack impact.

### 5.2 Evidence Collection & Post-Incident Analysis
* **Telemetry & Log Collection:** Preserve and analyze **firewall logs**, **IDS/IPS alert logs**, and raw packet captures (`tcpdump` / **Wireshark**) covering the incident window.
* **Root Cause & Attribution Review:** Correlate collected logs to identify attacker IP sources, spoofed patterns, and the exact entry vector.
* **Post-Incident Hardening:** Conduct a formal post-incident review (*lessons learned*) to update firewall policies, IDS/IPS signatures, and SIEM detection thresholds.

---

## 6. Recover

### 6.1 Critical Information Required for Immediate Recovery
* **Known-Good Baseline Configuration Backups:** Verified, secure offline/versioned backups of firewall rulesets, router configs, and switch configurations.
* **Network Architecture Documentation:** Up-to-date network topology diagrams showing subnets, VLANs, perimeter interfaces, and traffic dependencies.
* **Service Restoration Priority List:** Ranked inventory of core business services (design asset servers, web staging, client communication tools) versus non-essential services.
* **Incident Response Contact Roster:** Updated escalation contacts for internal IT/security leads, ISP/upstream DDoS support, and business management.

### 6.2 Structured Recovery Procedure
1. **Restore Clean Baseline Configurations:** Apply verified known-good configurations to the perimeter firewall and affected routers/switches, confirming ICMP filtering and anti-spoofing controls are active before re-exposing interfaces.
2. **Phased Service Restoration:** Bring core network services back online incrementally according to business priority, keeping non-essential services offline until network stability is confirmed.
3. **Integrity & Performance Validation:** Verify bandwidth utilization, packet-loss metrics, latency, and security control integrity (firewall/IDS/SIEM telemetry) before declaring normal multimedia agency operations restored.

---

## 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)

### Bối cảnh Tổ chức (Organizational Context)

* **Tổ chức:** Một công ty truyền thông đa phương tiện chuyên cung cấp dịch vụ thiết kế web, thiết kế đồ họa và tiếp thị truyền thông xã hội cho các doanh nghiệp nhỏ.
* **Mức độ phụ thuộc vận hành:** Nhân viên thiết kế, chuyên viên tiếp thị và lập trình viên web phụ thuộc liên tục vào kết nối mạng nội bộ, máy chủ chia sẻ tài nguyên thiết kế và truy cập Internet để đảm bảo tiến độ bàn giao dự án cho khách hàng.

---

### 1. Tóm tắt sự cố (Incident Summary)

Công ty truyền thông đa phương tiện đã gặp sự cố gián đoạn mạng nội bộ nghiêm trọng khiến toàn bộ hệ thống mạng ngừng phản hồi trong vòng **2 giờ**. Kết quả điều tra xác nhận nguyên nhân do một cuộc tấn công Từ chối dịch vụ (**Denial of Service — DoS**) sử dụng kỹ thuật làm ngập gói tin **ICMP Flood** (ICMP ping flood). Kẻ tấn công đã lợi dụng lỗ hổng từ một **tường lửa biên chưa được cấu hình (unconfigured firewall)** để gửi hàng loạt gói tin ICMP Echo Request ("ping") ở cường độ cao, làm cạn kiệt băng thông và tài nguyên xử lý của mạng nội bộ. Hệ quả là toàn bộ lưu lượng hợp lệ trong công ty không thể truy cập các tài nguyên mạng dùng chung. Đội ngũ quản lý sự cố đã xử lý bước đầu bằng cách chặn toàn bộ lưu lượng ICMP đến, tạm ngắt các dịch vụ mạng không thiết yếu để giảm tải và khôi phục các dịch vụ cốt lõi.

* **Thời gian gián đoạn:** `2 giờ`
* **Hình thức tấn công:** `ICMP Flood (Ping Flood) — Tấn công Từ chối dịch vụ (DoS)`
* **Nguyên nhân gốc rễ:** Tường lửa biên chưa được cấu hình, cho phép lưu lượng ICMP từ bên ngoài đi vào không giới hạn
* **Biện pháp xử lý ban đầu:** Chặn lưu lượng ICMP đến, tạm ngắt dịch vụ không thiết yếu và khôi phục các dịch vụ cốt lõi

---

### 2. Nhận diện (Identify)

* **Loại hình tấn công:** **Tấn công Từ chối dịch vụ ICMP Flood (Ping Flood DoS)** — tấn công làm cạn kiệt băng thông và tài nguyên xử lý gói tin ở tầng Mạng (Layer 3).
* **Hệ thống & Tài sản bị ảnh hưởng:**
  * **Tường lửa biên (Perimeter Firewall):** Điểm tiếp nhận lưu lượng vào nhưng thiếu quy tắc lọc bảo vệ.
  * **Thiết bị định tuyến & chuyển mạch nội bộ (Routers & Switches):** Hạ tầng truyền dẫn bị quá tải khi phải xử lý và chuyển tiếp lượng lớn gói tin ICMP.
  * **Máy chủ dịch vụ nội bộ:** Các máy chủ lưu trữ file thiết kế và web staging bị gián đoạn kết nối.
  * **Máy trạm nhân viên:** Máy tính của bộ phận thiết kế đồ họa, thiết kế web và tiếp thị truyền thông xã hội mất quyền truy cập tài nguyên mạng.
* **Lỗ hổng & Rủi ro đã xác định:**
  * **Thiếu kiểm soát lọc gói tin ICMP:** Tường lửa biên không chặn hoặc không giới hạn tốc độ đối với các gói ICMP Echo Request không mong muốn từ bên ngoài.
  * **Thiếu kiểm tra cấu hình chuẩn (Baseline Configuration):** Không có quy trình rà soát cấu hình định kỳ khiến tường lửa biên tồn tại ở trạng thái chưa được tăng cường bảo mật (unconfigured).

---

### 3. Bảo vệ — Kế hoạch phòng ngừa tương lai (Protect)

Để ngăn chặn các cuộc tấn công ICMP Flood tái diễn và gia cố vùng biên mạng, doanh nghiệp sẽ triển khai đồng bộ các biện pháp phòng ngừa sau:

1. **Cấu hình lại tường lửa biên (Lọc cổng/giao thức & Giới hạn tốc độ):**
   * Áp dụng chính sách **lọc cổng và giao thức (port & protocol filtering)** theo nguyên tắc mặc định từ chối (default-deny) đối với lưu lượng đi vào không cần thiết.
   * Cấu hình **giới hạn tốc độ (rate limiting)** nghiêm ngặt cho các gói tin ICMP đến (hoặc chặn hoàn toàn ICMP Echo Request từ Internet) nhằm ngăn chặn nguy cơ bão hòa băng thông.
2. **Kích hoạt xác minh địa chỉ IP nguồn (Anti-Spoofing):**
   * Bật tính năng **xác minh địa chỉ IP nguồn (Source IP address verification / Anti-spoofing / uRPF)** trên tường lửa biên để phát hiện và loại bỏ các gói tin ICMP giả mạo địa chỉ IP.
3. **Phân đoạn mạng & Nguyên tắc đặc quyền tối thiểu (Least Privilege):**
   * Thực hiện **phân đoạn mạng (network segmentation)** bằng VLAN và các vùng tường lửa nội bộ nhằm cô lập máy chủ quan trọng khỏi máy trạm văn phòng.
   * Áp dụng nguyên tắc **đặc quyền tối thiểu (Least Privilege)** cho tài khoản quản trị thiết bị mạng và quyền truy cập hệ thống.
4. **Kiểm tra cấu hình chuẩn định kỳ & Đào tạo nhận thức bảo mật:**
   * Thiết lập và kiểm tra định kỳ các **cấu hình chuẩn an toàn (baseline configuration audits)** cho toàn bộ thiết bị tường lửa và hạ tầng mạng.
   * Tổ chức đào tạo nhận thức an ninh mạng cho nhân viên để nhận biết sớm dấu hiệu bất thường và tuân thủ quy trình báo cáo sự cố.

---

### 4. Phát hiện (Detect)

Để nâng cao khả năng giám sát và rút ngắn thời gian phát hiện sự cố (MTTD), công ty sẽ triển khai các lớp giám sát chủ động sau:

1. **Phần mềm giám sát mạng & Hệ thống SIEM:**
   * Triển khai **phần mềm giám sát mạng (Network Monitoring Software)** kết hợp nền tảng **SIEM** nhằm theo dõi lưu lượng theo thời gian thực, thiết lập ngưỡng chuẩn và phát cảnh báo tự động ngay khi xuất hiện bất thường (như đột biến lưu lượng ICMP từ IP không tin cậy).
2. **Hệ thống phát hiện và ngăn chặn xâm nhập (IDS/IPS):**
   * Vận hành **IDS/IPS** tại vùng biên để thực hiện **phân tích sâu gói tin (deep packet inspection)**, nhận diện mẫu tấn công DoS/ICMP Flood và tự động lọc, chặn các gói tin ICMP đáng ngờ theo thời gian thực.
3. **Giám sát nhật ký truy cập ứng dụng & tài khoản:**
   * Theo dõi liên tục nhật ký truy cập ứng dụng và xác thực người dùng trong SIEM để phân biệt chính xác lưu lượng của nhân viên hợp lệ với các hoạt động truy cập trái phép.

---

### 5. Ứng phó (Respond)

#### 5.1 Quy trình ứng phó sự cố chuẩn (Incident Response Playbook)
1. **Ngăn chặn lây lan (Containment):** Nhanh chóng cô lập phân vùng mạng bị ảnh hưởng và áp dụng ngay quy tắc chặn địa chỉ IP nguồn, dải IP giả mạo hoặc giao thức độc hại (như ICMP đến) trên tường lửa biên và IPS.
2. **Vô hiệu hóa mối đe dọa (Eradication):** Tạm thời vô hiệu hóa các dịch vụ mạng không thiết yếu để giải phóng băng thông/CPU và triệt tiêu tác động làm quá tải hệ thống.

#### 5.2 Thu thập dữ liệu & Phân tích sau sự cố
* **Trích xuất nhật ký & gói tin:** Thu thập và phân tích **nhật ký tường lửa (firewall logs)**, **nhật ký IDS/IPS** cùng bản ghi gói tin (`tcpdump` / **Wireshark**) trong khung thời gian xảy ra sự cố.
* **Điều tra & Đánh giá sau sự cố (*Post-incident Review*):** Xác định nguồn tấn công, vector xâm nhập từ tường lửa chưa cấu hình, sau đó cập nhật quy tắc firewall, chữ ký IDS/IPS và ngưỡng cảnh báo SIEM.

---

### 6. Khôi phục (Recover)

#### 6.1 Thông tin thiết yếu cần có để khôi phục ngay lập tức
* **Bản sao lưu cấu hình chuẩn an toàn (*Known-Good Baseline Configurations*):** Bản sao lưu đã kiểm chứng của bộ quy tắc tường lửa, cấu hình router và switch.
* **Sơ đồ kiến trúc mạng:** Tài liệu topology mạng cập nhật thể hiện rõ các subnet, VLAN, cổng kết nối biên và sự phụ thuộc giữa các dịch vụ.
* **Danh sách ưu tiên khôi phục dịch vụ:** Thứ tự ưu tiên các dịch vụ kinh doanh cốt lõi (máy chủ tài nguyên thiết kế, web staging, công cụ giao tiếp khách hàng) so với dịch vụ phụ trợ.
* **Danh bạ đội ngũ ứng phó:** Thông tin liên hệ khẩn cấp của nhóm IT/Bảo mật nội bộ, nhà cung cấp dịch vụ mạng (ISP) và ban lãnh đạo.

#### 6.2 Quy trình khôi phục từng bước
1. **Khôi phục cấu hình sạch:** Nạp lại cấu hình chuẩn an toàn cho tường lửa biên và các thiết bị định tuyến/chuyển mạch, đảm bảo các rule lọc ICMP và chống giả mạo IP (anti-spoofing) đã kích hoạt trước khi mở lại kết nối.
2. **Bật lại dịch vụ theo mức độ ưu tiên:** Khôi phục từng bước các dịch vụ mạng cốt lõi phục vụ hoạt động thiết kế và tiếp thị trước, giữ các dịch vụ không thiết yếu ở trạng thái tắt cho đến khi hệ thống ổn định.
3. **Xác minh tính toàn vẹn & hiệu năng:** Kiểm tra mức sử dụng băng thông, độ trễ, tỷ lệ mất gói tin và dữ liệu giám sát từ firewall/IDS/SIEM để xác nhận hệ thống an toàn hoàn toàn trước khi đưa toàn bộ hoạt động công ty trở lại bình thường.
