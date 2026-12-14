# Incident Handler's Journal

**Course:** Course 6 — *Sound the Alarm: Detection and Response*  
**Focus Areas:** Incident Documentation (5 W's), Ransomware Triage, Spear Phishing Analysis, EDR & Backup Verification  
**Language:** English (Primary) | Vietnamese Translation Below  
**Status:** `Completed`  

---

## Entry 1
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

## Entry 2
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

## Entry 3: Network Packet Capture & Protocol Analysis
- **Date:** December 10, 2026
- **Entry:** 3
- **Description:** Captured and inspected live network traffic (`capture.pcap`) using `tcpdump` and Wireshark to analyze TCP three-way handshakes, DNS resolution queries, and unencrypted HTTP/ICMP packet headers during the **Detection and Analysis** phase of the NIST Incident Response Lifecycle.
- **The 5 W's:**
  - **Who:** SOC Security Analyst inspecting local network interface traffic (`eth0`) for anomalous connections or cleartext protocol exposure.
  - **What:** Captured live packets via `tcpdump`, filtered DNS, HTTP, ICMP, and TCP streams in Wireshark, and reconstructed an HTTP session to inspect application-layer payload headers.
  - **When:** Executed during active network traffic monitoring and packet inspection lab testing on December 10, 2026.
  - **Where:** On a Linux analysis workstation monitoring traffic between internal client hosts and external web/DNS servers.
  - **Why:** To establish baseline protocol behavior, verify TCP handshake completion (`SYN`, `SYN-ACK`, `ACK`), and identify potential cleartext credential or data exposure.
- **Tool(s) used:**
  - **`tcpdump`:** Command-line packet analyzer used (`sudo tcpdump -i eth0 -v -c 25 -w capture.pcap`) to capture raw network frames and save them in `.pcap` format for offline forensic inspection.
  - **Wireshark:** Graphical protocol analyzer used to apply display filters (`http`, `dns`, `icmp`, `tcp.port == 80`) and follow TCP streams to examine human-readable packet payloads.

---

## Entry 4
- **Date:** December 13, 2026
- **Entry:** 4
- **Description:** Configured and executed Suricata IDS/IPS using custom signature rules (`custom.rules`) against captured network traffic (`sample.pcap`) to trigger HTTP alerts and analyze structured telemetry logs (`fast.log` and `eve.json`). This activity aligns with the **Detection and Analysis** phase of the NIST Incident Response Lifecycle, focusing on signature-based network monitoring and flow correlation.
- **The 5 W's:**
  - **Who:** SOC Security Analyst monitoring internal subnet `$HOME_NET` (`172.21.224.0/20`) communicating with external web servers (`$EXTERNAL_NET`).
  - **What:** Triggered custom Suricata signature `sid:12345` (`msg:"GET on wire"`) detecting outbound HTTP `GET` requests over established TCP connections and correlated network flows via 16-digit `flow_id` identifiers.
  - **When:** Observed in packet capture telemetry timestamps (`12:38:34` and `12:38:58` UTC) during offline PCAP replay inspection.
  - **Where:** Internal client host `172.21.224.2` initiating outbound HTTP traffic on port `80` to external destination IPs `142.250.1.139` and `142.250.1.102`, logged under `/var/log/suricata/`.
  - **Why:** To validate custom IDS rule syntax (action, header, and rule options) and inspect multi-layered network telemetry for suspicious or unauthorized outbound web activity.
- **Tool(s) used:**
  - **Suricata IDS/IPS:** Replayed `sample.pcap` offline (`sudo suricata -r sample.pcap -S custom.rules -k none`) to evaluate signature conditions and generate alert and network telemetry logs.
  - **`jq` (Command-Line JSON Processor):** Parsed and filtered `/var/log/suricata/eve.json` to extract alert severity (`3`), signature names, destination IPs, and correlate full session telemetry using `flow_id`.

## Reflections / Notes (Course 6 Wrap-Up)

1. **Were there any specific activities that were challenging for you? Why or why not?**
   Transitioning from raw packet inspection in `tcpdump` and Wireshark to writing and querying structured rules in Suricata and `jq` was initially challenging because even a minor syntax or quoting error can break rule parsing or JSON filtering. Practicing step-by-step PCAP replay and isolating specific fields like `flow_id` helped overcome that learning curve.
2. **Has your understanding of incident detection and response changed since taking this course?**
   Yes, my understanding shifted from viewing security alerts as isolated events to treating incident response as a structured, repeatable lifecycle anchored in NIST phases and playbooks. I now recognize how clear documentation, chain-of-custody discipline, and blameless post-incident reviews directly strengthen organizational resilience.
3. **Was there a specific tool or concept that you enjoyed the most? Why?**
   I enjoyed working with Suricata IDS and `eve.json` telemetry the most because it bridges packet-level network visibility with SIEM-ready structured logging. Seeing how a single custom rule translates raw packet headers into actionable alerts and correlated `flow_id` records made network defense feel concrete and practical.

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

---

#### Mục 3: Bắt Gói tin Mạng & Phân tích Giao thức
- **Ngày ghi nhận (Date):** 10/12/2026
- **Số thứ tự (Entry):** 3
- **Mô tả (Description):** Bắt và kiểm tra lưu lượng mạng thực tế (`capture.pcap`) bằng `tcpdump` và Wireshark để phân tích quy trình bắt tay ba bước TCP, truy vấn phân giải tên miền DNS và tiêu đề gói tin HTTP/ICMP không mã hóa trong giai đoạn **Phát hiện và Phân tích (Detection and Analysis)** của vòng đời ứng phó sự cố NIST.
- **Phân tích 5 W's:**
  - **Ai gây ra / thực hiện? (Who):** Chuyên viên phân tích bảo mật SOC giám sát lưu lượng trên giao diện mạng cục bộ (`eth0`) nhằm phát hiện kết nối bất thường hoặc rò rỉ giao thức dạng văn bản thuần.
  - **Chuyện gì đã xảy ra? (What):** Thu thập gói tin trực tiếp qua `tcpdump`, áp dụng bộ lọc hiển thị cho DNS, HTTP, ICMP và TCP trong Wireshark, đồng thời tái dựng luồng HTTP để kiểm tra dữ liệu tầng ứng dụng.
  - **Sự cố / hoạt động xảy ra khi nào? (When):** Thực hiện trong phiên giám sát lưu lượng mạng và kiểm thử phân tích gói tin ngày 10/12/2026.
  - **Xảy ra ở đâu? (Where):** Trên máy trạm phân tích Linux giám sát kết nối giữa các máy khách nội bộ với máy chủ web và DNS bên ngoài.
  - **Tại sao thực hiện? (Why):** Nhằm thiết lập chuẩn hành vi giao thức mạng, xác minh quá trình thiết lập kết nối TCP (`SYN`, `SYN-ACK`, `ACK`) và phát hiện nguy cơ lộ lọt dữ liệu không mã hóa.
- **Công cụ sử dụng (Tool(s) Used):**
  - **`tcpdump`:** Công cụ phân tích gói tin dòng lệnh (`sudo tcpdump -i eth0 -v -c 25 -w capture.pcap`) dùng để bắt khung dữ liệu mạng thô và lưu thành tệp `.pcap` phục vụ điều tra ngoại tuyến.
  - **Wireshark:** Công cụ phân tích giao thức đồ họa dùng để lọc lưu lượng (`http`, `dns`, `icmp`, `tcp.port == 80`) và theo dõi luồng TCP (`Follow TCP Stream`) nhằm đọc nội dung gói tin.

---

#### Mục 4: Giám sát Cảnh báo & Nhật ký Cấu trúc với Suricata IDS
- **Ngày (Date):** 13/12/2026
- **Số mục (Entry):** 4
- **Mô tả (Description):** Cấu hình và vận hành hệ thống Suricata IDS/IPS với tệp quy tắc tùy chỉnh (`custom.rules`) trên dữ liệu bắt gói tin mạng (`sample.pcap`) để kích hoạt cảnh báo HTTP và phân tích nhật ký cấu trúc (`fast.log` và `eve.json`). Hoạt động này thuộc giai đoạn **Phát hiện và Phân tích (Detection and Analysis)** trong vòng đời ứng phó sự cố NIST, tập trung vào giám sát mạng dựa trên chữ ký và đối chiếu luồng kết nối.
- **5 yếu tố cốt lõi (The 5 W's):**
  - **Ai (Who):** Chuyên viên phân tích bảo mật SOC giám sát dải mạng nội bộ `$HOME_NET` (`172.21.224.0/20`) kết nối ra các máy chủ web bên ngoài (`$EXTERNAL_NET`).
  - **Cái gì (What):** Kích hoạt chữ ký Suricata tùy chỉnh `sid:12345` (`msg:"GET on wire"`) phát hiện các yêu cầu HTTP `GET` đi ra trên kết nối TCP đã thiết lập và liên kết luồng mạng qua mã `flow_id` 16 chữ số.
  - **Khi nào (When):** Ghi nhận tại các mốc thời gian trong tệp bắt gói tin (`12:38:34` và `12:38:58` UTC) trong quá trình chạy lại PCAP ngoại tuyến.
  - **Ở đâu (Where):** Máy trạm nội bộ `172.21.224.2` gửi lưu lượng HTTP qua cổng `80` tới các IP đích bên ngoài `142.250.1.139` và `142.250.1.102`, lưu nhật ký tại `/var/log/suricata/`.
  - **Tại sao (Why):** Nhằm kiểm thử cú pháp quy tắc IDS tùy chỉnh (hành động, tiêu đề, tùy chọn) và phân tích dữ liệu đo lường mạng đa tầng để phát hiện lưu lượng web bất thường hoặc trái phép.
- **Công cụ sử dụng (Tool(s) used):**
  - **Suricata IDS/IPS:** Chạy lại tệp `sample.pcap` ngoại tuyến (`sudo suricata -r sample.pcap -S custom.rules -k none`) để đối chiếu điều kiện chữ ký và xuất nhật ký cảnh báo cùng dữ liệu lưu lượng.
  - **`jq` (Trình xử lý JSON dòng lệnh):** Phân tích và lọc tệp `/var/log/suricata/eve.json` để trích xuất mức độ nghiêm trọng (`severity: 3`), tên chữ ký, IP đích và xâu chuỗi toàn bộ phiên kết nối qua `flow_id`.

## Chiêm nghiệm & Ghi chú (Tổng kết Course 6)

1. **Có hoạt động nào gây khó khăn cho bạn không? Tại sao có hoặc tại sao không?**
   Việc chuyển từ phân tích gói tin thô trên `tcpdump` và Wireshark sang viết quy tắc Suricata và truy vấn JSON bằng `jq` ban đầu khá thử thách vì chỉ một lỗi nhỏ về cú pháp hoặc dấu ngoặc cũng khiến lệnh lọc thất bại. Thực hành chạy lại từng tệp PCAP và tách riêng từng trường như `flow_id` đã giúp mình làm chủ quy trình này.
2. **Hiểu biết của bạn về phát hiện và ứng phó sự cố đã thay đổi như thế nào sau khóa học?**
   Có, góc nhìn của mình đã chuyển từ việc xem các cảnh báo bảo mật là những sự kiện rời rạc sang tiếp cận ứng phó sự cố theo một vòng đời bài bản, có tính lặp lại dựa trên khung NIST và playbook. Mình nhận ra tầm quan trọng của việc ghi chép rõ ràng, bảo quản chuỗi bằng chứng và họp rút kinh nghiệm không đổ lỗi giúp nâng cao năng lực phòng thủ của tổ chức.
3. **Bạn thích công cụ hoặc khái niệm nào nhất? Tại sao?**
   Mình thích làm việc với Suricata IDS và dữ liệu đo lường `eve.json` nhất vì nó kết nối trực tiếp khả năng quan sát gói tin tầng mạng với định dạng nhật ký có cấu trúc sẵn sàng cho SIEM. Việc thấy một quy tắc tùy chỉnh chuyển đổi các tiêu đề gói tin thô thành cảnh báo hữu ích và các bản ghi `flow_id` liên kết chặt chẽ giúp công việc phòng thủ mạng trở nên rất thực tế.
