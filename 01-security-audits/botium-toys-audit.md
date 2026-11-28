# Internal IT Security Audit — Botium Toys

**Course:** Course 2 — *Play It Safe: Manage Security Risks* (Portfolio Activity)  
**Frameworks & Standards:** NIST Cybersecurity Framework (CSF), PCI DSS, GDPR  
**Language:** English (Primary) | Vietnamese Translation Below  
**Status:** `Completed`  

---

## 1. Executive Summary

This internal IT security audit evaluates the cybersecurity control posture and regulatory compliance readiness of **Botium Toys**, a U.S.-based toy retailer operating a single physical location (housing corporate offices, a retail storefront, and an inventory warehouse) that is expanding its online e-commerce business into the European Union (EU). Assessed against the **NIST Cybersecurity Framework (CSF)**, **Payment Card Industry Data Security Standard (PCI DSS)**, and **General Data Protection Regulation (GDPR)**, Botium Toys currently presents **High** and **Critical** risk exposures across technical, administrative, and compliance controls. Key gaps include the absence of Least Privilege access controls, lack of network segmentation between payment/POS infrastructure and office systems, missing Multi-Factor Authentication (MFA), incomplete data encryption, no formal Disaster Recovery / Business Continuity Plan (DR/BCP), and non-compliance with PCI DSS cardholder storage and GDPR privacy mandates. A prioritized remediation roadmap is provided to reduce breach exposure and establish compliance readiness.

* **Overall Risk Posture:** `High`
* **Primary Compliance Mandates:** `NIST CSF`, `PCI DSS` (in-house online payment processing), `GDPR` (EU customer data operations)
* **Critical Gaps Identified:** Missing Least Privilege, flat unsegmented network, no MFA, incomplete encryption, absent DR/BCP, and PCI DSS / GDPR non-compliance.

---

## 2. Scenario & Scope

### 2.1 Organizational Profile
* **Organization:** Botium Toys
* **Operational Footprint:** Single U.S. physical facility combining corporate offices, a physical storefront, and a warehouse, alongside an expanding online e-commerce platform serving EU customers.
* **Payment Processing Model:** Online payment transactions are processed in-house, placing cardholder processing, transmission, and storage environments directly in scope for **PCI DSS**.
* **EU Market Expansion:** Processing and storing personal data of EU residents places Botium Toys under **GDPR** regulatory obligations.

### 2.2 Scope & Audit Goals
* Assess current administrative, technical, and physical safeguards using the **Controls & Compliance Checklist**.
* Evaluate alignment across the five **NIST CSF** core functions (*Identify, Protect, Detect, Respond, Recover*).
* Identify regulatory compliance gaps impacting payment card security (**PCI DSS**) and European customer data privacy (**GDPR**).

### 2.3 Assets Audited
* **Point-of-Sale (POS) Systems:** Retail checkout terminals operating inside the physical storefront.
* **Customer & Payment Database Servers:** Back-end databases storing customer Personally Identifiable Information (PII) and payment card data.
* **Inventory Management System:** Warehouse tracking and stock control systems.
* **E-Commerce Storefront:** Public-facing online store handling customer orders and in-house payment processing.
* **Internal Corporate Network:** Shared local area network linking corporate workstations, storefront POS terminals, warehouse equipment, and back-end servers.

---

## 3. Methodology & Tools

* **Core Risk Framework:** NIST Cybersecurity Framework (CSF) — *Identify (ID), Protect (PR), Detect (DE), Respond (RS), Recover (RC)*
* **Compliance Standards:**
  * **PCI DSS:** Network isolation of the Cardholder Data Environment (CDE), strong access control, encryption of stored/transmitted cardholder data.
  * **GDPR:** Data protection by design and default, lawful data processing, retention limits, and breach notification readiness.
* **Assessment Artifacts:** Internal IT Security Controls & Compliance Checklist mapped to the **CIA Triad** (*Confidentiality, Integrity, Availability*).

---

## 4. Technical Findings & Analysis

### 4.1 Controls & Compliance Checklist Matrix

| Control Area | Category | Current Status | NIST CSF / Standard Mapping | Identified Gap & Business Risk | Severity |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Principle of Least Privilege** | Technical | `Missing / Partial` | NIST `PR.AC-4` | Employees and accounts hold excessive permissions beyond job duties, amplifying insider threat and lateral movement risk. | `Critical` |
| **Network Segmentation** | Technical | `Missing` | NIST `PR.AC-5` / PCI DSS | Storefront POS systems, payment servers, and corporate office workstations share a flat network without firewall isolation. | `Critical` |
| **Multi-Factor Authentication (MFA)** | Technical | `Missing` | NIST `PR.AC-7` / PCI DSS | Single-factor password authentication leaves admin portals, customer databases, and e-commerce backends vulnerable to credential theft. | `High` |
| **Data Encryption** | Technical | `Partial / Missing` | NIST `PR.DS-1`, `PR.DS-2` / PCI DSS / GDPR | Sensitive PII and payment records lack comprehensive encryption at rest and in transit. | `Critical` |
| **Disaster Recovery & Business Continuity (DR/BCP)** | Administrative | `Missing` | NIST `RC.RP-1`, `PR.IP-9` | No formal DR/BCP exists to restore POS, warehouse, and e-commerce operations after a cyberattack, hardware failure, or physical disruption. | `High` |
| **PCI DSS Cardholder Controls** | Compliance | `Non-Compliant` | PCI DSS | In-house payment processing fails cardholder data storage, network isolation, and access governance requirements. | `Critical` |
| **GDPR Privacy Governance** | Compliance | `Non-Compliant` | GDPR | Lacks documented EU data protection controls, retention limits, consent/privacy workflows, and 72-hour breach reporting procedures. | `High` |

### 4.2 Detailed Risk Analysis
1. **Technical Control Deficiencies:**
   * **Lack of Least Privilege & MFA:** Compromised credentials on any corporate endpoint can immediately escalate into unauthorized access to customer PII, inventory records, or payment databases.
   * **Flat Network Architecture:** Without network segmentation separating the Cardholder Data Environment (POS and payment servers) from general office traffic, malware or intrusion on an office computer can pivot directly to payment infrastructure.
   * **Incomplete Encryption:** Unencrypted or weakly protected customer and cardholder data violates both PCI DSS and GDPR security-of-processing obligations, increasing breach impact.
2. **Administrative & Compliance Deficiencies:**
   * **Absent DR/BCP:** Because offices, retail operations, and warehousing share one physical site, an unmitigated outage or ransomware event would halt all physical and online revenue channels simultaneously.
   * **Regulatory Exposure:** Continuing in-house payment processing and EU e-commerce without PCI DSS and GDPR compliance exposes Botium Toys to merchant account revocation, card-brand penalties, and severe GDPR statutory fines.

---

## 5. Remediation & Recommendations

| Priority | Recommendation | Affected Assets | Standard Mapping | Target Window |
| :--- | :--- | :--- | :--- | :--- |
| **P1 — Immediate** | **Deploy Multi-Factor Authentication (MFA)** across all administrative, database, e-commerce, and remote-access accounts. | User/Admin Accounts, E-Commerce, DB | NIST `PR.AC-7`, PCI DSS | `0–30 Days` |
| **P1 — Immediate** | **Implement Network Segmentation** (VLANs + internal firewalls) to isolate POS terminals and payment databases from corporate office and warehouse networks. | POS, Payment DB, Internal Network | NIST `PR.AC-5`, PCI DSS | `0–30 Days` |
| **P1 — Immediate** | **Enforce Comprehensive Encryption** (AES-256 at rest for databases/backups; TLS 1.2/1.3 in transit for e-commerce and internal payment flows). | Databases, E-Commerce, POS | NIST `PR.DS-1/2`, PCI DSS, GDPR | `0–30 Days` |
| **P2 — Short-Term** | **Enforce Principle of Least Privilege (PoLP) & RBAC** via role-based access reviews and removal of unnecessary administrative rights. | All IT & Warehouse Systems | NIST `PR.AC-4` | `30–60 Days` |
| **P2 — Short-Term** | **Establish PCI DSS & GDPR Compliance Processes** (cardholder data minimization/tokenization, EU privacy notices, data retention policies, and incident notification runbooks). | Payment Systems, Customer DB | PCI DSS, GDPR | `30–60 Days` |
| **P3 — Medium-Term** | **Create and Test a Formal DR/BCP** including encrypted off-site backups, defined RTO/RPO objectives, and tabletop recovery exercises. | Single Physical Facility, DB, E-Commerce | NIST `RC.RP-1` | `60–90 Days` |

---

## 🇻🇳 Bản dịch Tiếng Việt (Vietnamese Translation)

### 1. Tóm tắt điều hành (Executive Summary)

Báo cáo kiểm toán bảo mật CNTT nội bộ này đánh giá hiện trạng các biện pháp kiểm soát an ninh mạng và mức độ sẵn sàng tuân thủ pháp lý của **Botium Toys** — một doanh nghiệp bán lẻ đồ chơi tại Hoa Kỳ vận hành tại một địa điểm vật lý duy nhất (gồm văn phòng công ty, cửa hàng bán lẻ và kho bãi) và đang mở rộng kênh thương mại điện tử sang thị trường Liên minh Châu Âu (EU). Khi đối chiếu với khung **NIST Cybersecurity Framework (CSF)**, tiêu chuẩn **PCI DSS** và quy định **GDPR**, Botium Toys hiện tồn tại nhiều lỗ hổng mức độ **Cao (High)** và **Nghiêm trọng (Critical)** trên cả phương diện kỹ thuật, quản trị và tuân thủ. Các thiếu sót trọng tâm bao gồm: chưa áp dụng nguyên tắc đặc quyền tối thiểu (Least Privilege), thiếu phân đoạn mạng giữa hệ thống POS/thanh toán và mạng văn phòng, chưa triển khai xác thực đa yếu tố (MFA), mã hóa dữ liệu chưa toàn diện, thiếu kế hoạch khắc phục thảm họa/duy trì hoạt động (DR/BCP) và chưa đáp ứng yêu cầu tuân thủ PCI DSS cũng như GDPR. Báo cáo đưa ra lộ trình khắc phục theo thứ tự ưu tiên nhằm giảm thiểu rủi ro rò rỉ dữ liệu và đảm bảo tuân thủ quy định.

* **Mức độ rủi ro tổng thể:** `Cao (High)`
* **Khung & Quy chuẩn tuân thủ chính:** `NIST CSF`, `PCI DSS` (xử lý thanh toán trực tuyến nội bộ), `GDPR` (xử lý dữ liệu khách hàng tại EU)
* **Các lỗ hổng nghiêm trọng đã xác định:** Thiếu Least Privilege, mạng phẳng chưa phân đoạn, chưa có MFA, mã hóa chưa đầy đủ, thiếu DR/BCP và chưa tuân thủ PCI DSS / GDPR.

---

### 2. Kịch bản & Phạm vi (Scenario & Scope)

#### 2.1 Bối cảnh tổ chức
* **Tổ chức:** Botium Toys
* **Quy mô vận hành:** Một địa điểm vật lý duy nhất tại Hoa Kỳ tích hợp văn phòng, cửa hàng bán lẻ và kho hàng, đồng thời vận hành trang thương mại điện tử phục vụ khách hàng tại Mỹ và mở rộng sang thị trường EU.
* **Mô hình xử lý thanh toán:** Doanh nghiệp tự xử lý giao dịch thanh toán trực tuyến nội bộ thay vì chuyển hoàn toàn cho bên thứ ba, do đó toàn bộ môi trường xử lý, truyền tải và lưu trữ dữ liệu thẻ nằm trong phạm vi điều chỉnh của **PCI DSS**.
* **Mở rộng thị trường EU:** Việc thu thập và lưu trữ dữ liệu cá nhân của công dân/cư dân EU đặt Botium Toys dưới sự điều chỉnh bắt buộc của **GDPR**.

#### 2.2 Phạm vi & Mục tiêu kiểm toán
* Đánh giá các biện pháp kiểm soát hành chính, kỹ thuật và vật lý hiện có thông qua **Bảng kiểm soát & tuân thủ (Controls & Compliance Checklist)**.
* Đối chiếu mức độ trưởng thành của hệ thống với 5 chức năng cốt lõi của **NIST CSF** (*Identify, Protect, Detect, Respond, Recover*).
* Xác định các khoảng trống tuân thủ ảnh hưởng đến an toàn dữ liệu thẻ thanh toán (**PCI DSS**) và quyền riêng tư dữ liệu người dùng Châu Âu (**GDPR**).

#### 2.3 Tài sản được kiểm toán (Assets Audited)
* **Hệ thống POS tại cửa hàng:** Các thiết bị thanh toán bán lẻ hoạt động tại cửa hàng vật lý.
* **Máy chủ cơ sở dữ liệu khách hàng & thanh toán:** Hệ thống lưu trữ thông tin định danh cá nhân (PII) và dữ liệu thẻ thanh toán.
* **Hệ thống quản lý kho (Inventory Management System):** Hạ tầng theo dõi và quản lý tồn kho.
* **Trang thương mại điện tử (E-Commerce Storefront):** Website bán hàng trực tuyến xử lý đơn hàng và thanh toán nội bộ.
* **Mạng nội bộ công ty (Internal Corporate Network):** Mạng LAN dùng chung kết nối máy trạm văn phòng, thiết bị POS cửa hàng, hệ thống kho và máy chủ nội bộ.

---

### 3. Phương pháp & Công cụ sử dụng (Methodology & Tools)

* **Khung quản trị rủi ro chính:** NIST Cybersecurity Framework (CSF) — *Nhận diện (Identify), Bảo vệ (Protect), Phát hiện (Detect), Phản ứng (Respond), Phục hồi (Recover)*.
* **Chuẩn tuân thủ đối chiếu:**
  * **PCI DSS:** Cô lập mạng Môi trường Dữ liệu Thẻ (CDE), kiểm soát truy cập chặt chẽ và mã hóa dữ liệu thẻ khi lưu trữ/truyền tải.
  * **GDPR:** Bảo vệ dữ liệu ngay từ khâu thiết kế (Privacy by Design), tính hợp pháp khi xử lý dữ liệu, giới hạn lưu trữ và sẵn sàng thông báo sự cố.
* **Công cụ đánh giá:** Bảng kiểm tra kiểm soát bảo mật & tuân thủ nội bộ (Controls & Compliance Checklist) gắn với bộ ba **CIA Triad** (*Bảo mật - Confidentiality, Toàn vẹn - Integrity, Sẵn sàng - Availability*).

---

### 4. Kết quả phân tích kỹ thuật (Technical Findings & Analysis)

#### 4.1 Ma trận kiểm soát & tuân thủ

| Hạng mục kiểm soát | Phân loại | Trạng thái hiện tại | Ánh xạ NIST CSF / Chuẩn | Thiếu sót & Rủi ro nghiệp vụ | Mức độ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Nguyên tắc đặc quyền tối thiểu (Least Privilege)** | Kỹ thuật | `Thiếu / Một phần` | NIST `PR.AC-4` | Nhân viên và tài khoản được cấp quyền vượt quá nhu cầu công việc, làm tăng rủi ro nội gián và di chuyển ngang khi bị xâm nhập. | `Nghiêm trọng` |
| **Phân đoạn mạng (Network Segmentation)** | Kỹ thuật | `Thiếu` | NIST `PR.AC-5` / PCI DSS | Hệ thống POS, máy chủ thanh toán và máy tính văn phòng dùng chung một mạng phẳng, không có tường lửa cô lập. | `Nghiêm trọng` |
| **Xác thực đa yếu tố (MFA)** | Kỹ thuật | `Thiếu` | NIST `PR.AC-7` / PCI DSS | Xác thực chỉ dùng mật khẩu khiến cổng quản trị, CSDL khách hàng và hệ thống e-commerce dễ bị chiếm đoạt khi lộ thông tin đăng nhập. | `Cao` |
| **Mã hóa dữ liệu (Encryption)** | Kỹ thuật | `Một phần / Thiếu` | NIST `PR.DS-1`, `PR.DS-2` / PCI DSS / GDPR | Dữ liệu PII nhạy cảm và thông tin thẻ thanh toán chưa được mã hóa toàn diện cả khi lưu trữ lẫn khi truyền tải. | `Nghiêm trọng` |
| **Kế hoạch khắc phục thảm họa & duy trì hoạt động (DR/BCP)** | Quản trị | `Thiếu` | NIST `RC.RP-1`, `PR.IP-9` | Không có quy trình DR/BCP để khôi phục POS, kho hàng và website bán hàng khi xảy ra tấn công mạng, hỏng phần cứng hoặc sự cố vật lý. | `Cao` |
| **Kiểm soát dữ liệu thẻ PCI DSS** | Tuân thủ | `Không đạt` | PCI DSS | Mô hình tự xử lý thanh toán chưa đáp ứng yêu cầu lưu trữ bảo mật dữ liệu thẻ, cô lập mạng và kiểm toán truy cập. | `Nghiêm trọng` |
| **Quản trị quyền riêng tư GDPR** | Tuân thủ | `Không đạt` | GDPR | Thiếu biện pháp bảo vệ dữ liệu người dùng EU theo chuẩn mực, chính sách lưu trữ/xóa dữ liệu và quy trình báo cáo sự cố trong 72 giờ. | `Cao` |

#### 4.2 Phân tích rủi ro chi tiết
1. **Thiếu sót về kiểm soát kỹ thuật:**
   * **Thiếu Least Privilege & MFA:** Chỉ cần một tài khoản văn phòng bị lộ mật khẩu, kẻ tấn công có thể truy cập trực tiếp vào dữ liệu khách hàng, hệ thống kho hoặc cơ sở dữ liệu thanh toán.
   * **Kiến trúc mạng phẳng:** Việc không tách biệt Môi trường Dữ liệu Thẻ (POS và máy chủ thanh toán) khỏi mạng văn phòng khiến mã độc hoặc xâm nhập từ máy nhân viên có thể tấn công thẳng vào hạ tầng thanh toán.
   * **Mã hóa chưa toàn diện:** Dữ liệu thẻ và PII không được mã hóa đầy đủ vi phạm trực tiếp yêu cầu bảo vệ dữ liệu của PCI DSS và GDPR, làm tăng mức độ thiệt hại nếu xảy ra rò rỉ.
2. **Thiếu sót về quản trị & tuân thủ:**
   * **Thiếu DR/BCP:** Do văn phòng, cửa hàng và kho hàng nằm chung một địa điểm vật lý, một sự cố ransomware hoặc mất kết nối nghiêm trọng có thể làm tê liệt đồng thời cả doanh thu tại quầy lẫn trực tuyến.
   * **Rủi ro pháp lý:** Tiếp tục xử lý thanh toán nội bộ và bán hàng sang EU khi chưa đạt chuẩn PCI DSS và GDPR có thể dẫn tới việc bị đình chỉ cổng thanh toán, phạt từ tổ chức thẻ và án phạt hành chính nặng từ cơ quan quản lý EU.

---

### 5. Khuyến nghị & Biện pháp khắc phục (Remediation & Recommendations)

| Ưu tiên | Hành động khuyến nghị | Phạm vi áp dụng | Ánh xạ chuẩn | Thời hạn mục tiêu |
| :--- | :--- | :--- | :--- | :--- |
| **P1 — Khẩn cấp** | **Triển khai xác thực đa yếu tố (MFA)** cho toàn bộ tài khoản quản trị, CSDL, trang e-commerce và truy cập từ xa. | Tài khoản người dùng/admin, E-Commerce, DB | NIST `PR.AC-7`, PCI DSS | `0–30 ngày` |
| **P1 — Khẩn cấp** | **Thực hiện phân đoạn mạng (Network Segmentation)** bằng VLAN và tường lửa nội bộ để cô lập hoàn toàn POS và máy chủ thanh toán khỏi mạng văn phòng/kho. | POS, Payment DB, Mạng nội bộ | NIST `PR.AC-5`, PCI DSS | `0–30 ngày` |
| **P1 — Khẩn cấp** | **Triển khai mã hóa dữ liệu toàn diện** (AES-256 cho dữ liệu lưu trữ/sao lưu; TLS 1.2/1.3 cho truyền tải thanh toán và e-commerce). | CSDL, E-Commerce, POS | NIST `PR.DS-1/2`, PCI DSS, GDPR | `0–30 ngày` |
| **P2 — Ngắn hạn** | **Áp dụng nguyên tắc Least Privilege & RBAC** thông qua rà soát quyền định kỳ và thu hồi quyền quản trị không cần thiết. | Toàn bộ hệ thống CNTT & kho | NIST `PR.AC-4` | `30–60 ngày` |
| **P2 — Ngắn hạn** | **Xây dựng quy trình tuân thủ PCI DSS & GDPR** (giảm thiểu/token hóa dữ liệu thẻ, thông báo quyền riêng tư EU, chính sách lưu trữ và quy trình báo cáo vi phạm). | Hệ thống thanh toán, CSDL khách hàng | PCI DSS, GDPR | `30–60 ngày` |
| **P3 — Trung hạn** | **Xây dựng và diễn tập kế hoạch DR/BCP chính thức** bao gồm sao lưu mã hóa ngoài địa điểm (off-site), mục tiêu RTO/RPO và kịch bản phục hồi. | Cơ sở vật lý, DB, E-Commerce | NIST `RC.RP-1` | `60–90 ngày` |
