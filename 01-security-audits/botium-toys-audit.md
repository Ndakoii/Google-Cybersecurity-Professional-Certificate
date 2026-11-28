# Internal IT Security Audit — Botium Toys

**Course:** Course 2 — *Play It Safe: Manage Security Risks* (Portfolio Activity)  
**Frameworks & Standards:** NIST Cybersecurity Framework (CSF), PCI DSS, GDPR  
**Status:** `Completed`  

---

## 1. Executive Summary

This internal IT security audit assesses the cybersecurity control posture and regulatory compliance readiness of **Botium Toys**, a U.S.-based toy retailer operating a single physical facility (combining corporate offices, a retail storefront, and a warehouse) that is expanding its e-commerce presence into the European Union (EU). Evaluated against the **NIST Cybersecurity Framework (CSF)**, **Payment Card Industry Data Security Standard (PCI DSS)**, and **General Data Protection Regulation (GDPR)**, the organization currently exhibits significant **High** and **Critical** security gaps across both technical and administrative domains. Immediate remediation—centered on Multi-Factor Authentication (MFA), network segmentation, Least Privilege access controls, end-to-end encryption, and formal Disaster Recovery planning—is required to mitigate breach risk and achieve compliance.

* **Overall Risk Posture:** `High`
* **Primary Compliance Mandates:** `PCI DSS` (in-house online payment processing), `GDPR` (EU customer data privacy), `NIST CSF`
* **Critical Gaps Identified:** Absence of Least Privilege & MFA, flat/unsegmented network, incomplete encryption, missing DRP/BCP, and non-compliance with PCI DSS & GDPR controls.

---

## 2. Scenario & Scope

### 2.1 Organizational Profile
* **Organization:** Botium Toys
* **Footprint:** Single physical headquarters in the United States housing corporate offices, retail storefront, and inventory warehouse, alongside a growing online storefront serving U.S. and EU customers.
* **In-House Payment Processing:** Online payment transactions are processed internally rather than fully offloaded to a third-party processor, placing systems directly in scope for **PCI DSS**.
* **International Expansion:** Handling personal data of EU residents places customer data processing and storage under **GDPR** jurisdiction.

### 2.2 Scope & Objectives
* Evaluate existing administrative, technical, and physical safeguards using the **Controls & Compliance Checklist**.
* Map control maturity against the five **NIST CSF** core functions (*Identify, Protect, Detect, Respond, Recover*).
* Identify compliance violations affecting cardholder data (**PCI DSS**) and EU consumer privacy (**GDPR**).

### 2.3 Assets Evaluated
* **Point-of-Sale (POS) Systems:** Retail checkout terminals at the physical storefront.
* **Customer & Payment Database Servers:** Back-end systems storing customer PII and payment card records.
* **Inventory Management System:** Warehouse tracking and stock management infrastructure.
* **E-Commerce Storefront:** Public-facing web application processing online orders and payments.
* **Internal Corporate Network:** Shared local network connecting offices, storefront POS, warehouse systems, and back-end servers.

---

## 3. Methodology & Tools Used

* **Primary Framework:** NIST Cybersecurity Framework (CSF) — *Identify (ID), Protect (PR), Detect (DE), Respond (RS), Recover (RC)*
* **Compliance Baselines:** PCI DSS (cardholder data protection & network isolation), GDPR (lawful processing, data protection by design, breach readiness)
* **Assessment Instrument:** Internal IT Controls & Compliance Checklist mapped to the CIA Triad (*Confidentiality, Integrity, Availability*)

---

## 4. Findings & Analysis

### 4.1 Controls & Compliance Checklist Summary

| Control Domain | Control Type | Current Status | NIST CSF / Standard Mapping | Gap & Risk Description | Severity |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Least Privilege & Access Control** | Technical | `Missing / Partial` | NIST `PR.AC-4` | Excessive administrative and user permissions expose sensitive customer, payment, and inventory systems to insider misuse or lateral movement. | `Critical` |
| **Network Segmentation** | Technical | `Missing` | NIST `PR.AC-5` / PCI DSS Req. 1 | POS terminals, payment databases, and office workstations share a flat internal network without isolation or firewall boundaries. | `Critical` |
| **Multi-Factor Authentication (MFA)** | Technical | `Missing` | NIST `PR.AC-7` / PCI DSS Req. 8 | Accounts accessing critical databases, e-commerce admin portals, and internal systems rely on single-factor authentication. | `High` |
| **Data Encryption (At Rest & In Transit)** | Technical | `Partial / Missing` | NIST `PR.DS-1`, `PR.DS-2` / PCI DSS / GDPR | Customer PII and payment card data lack comprehensive encryption across storage and internal transmission paths. | `Critical` |
| **Disaster Recovery & Business Continuity (DRP/BCP)** | Administrative | `Missing` | NIST `RC.RP-1`, `PR.IP-9` | No formal DRP/BCP exists to restore POS, warehouse, and e-commerce operations following ransomware, hardware failure, or site disruption. | `High` |
| **PCI DSS Payment Data Governance** | Compliance | `Non-Compliant` | PCI DSS | In-house payment processing lacks required cardholder data environment (CDE) controls, access logging, and retention limits. | `Critical` |
| **GDPR Privacy & Data Protection** | Compliance | `Non-Compliant` | GDPR Art. 25, 32, 33 | Lacks documented EU data protection safeguards, consent/retention governance, and 72-hour breach notification readiness. | `High` |

### 4.2 Detailed Audit Observations

1. **Technical Control Deficiencies**
   * **Absence of Principle of Least Privilege:** Users and service accounts hold broader access than required for their job functions, increasing blast radius if an endpoint or credential is compromised.
   * **Lack of Network Segmentation:** Because the retail POS systems and payment database reside on the same network segment as general corporate office devices, a single phishing compromise on an office workstation could lead directly to cardholder data exfiltration.
   * **Missing MFA & Incomplete Encryption:** Without MFA, stolen credentials allow direct access to critical assets; without full encryption at rest and in transit, sensitive PII and payment records remain readable if intercepted or exfiltrated.

2. **Administrative & Compliance Deficiencies**
   * **Missing DRP / BCP:** A disruptive outage at the single physical facility or database server could halt storefront sales, warehouse fulfillment, and online orders indefinitely due to the lack of tested backups and recovery procedures.
   * **PCI DSS & GDPR Exposure:** Non-compliance exposes Botium Toys to card-brand penalties, inability to process online payments, and substantial GDPR regulatory fines as EU operations scale.

---

## 5. Remediation & Recommendations

| Priority | Remediation Action | Target Scope | Framework / Standard | Timeline |
| :--- | :--- | :--- | :--- | :--- |
| **P1 — Immediate** | **Enforce MFA** across all administrative, database, e-commerce, and remote-access accounts. | All user & admin accounts | NIST `PR.AC-7`, PCI DSS | `0–30 Days` |
| **P1 — Immediate** | **Implement Network Segmentation** using VLANs and internal firewalls to isolate the Cardholder Data Environment (POS & payment DB) from office and guest networks. | POS, Payment DB, Office LAN | NIST `PR.AC-5`, PCI DSS | `0–30 Days` |
| **P1 — Immediate** | **Deploy Comprehensive Encryption** (AES-256 at rest for PII/cardholder databases; TLS 1.2/1.3 in transit for e-commerce and internal APIs). | Databases, E-commerce, POS | NIST `PR.DS-1/2`, PCI DSS, GDPR | `0–30 Days` |
| **P2 — Short-Term** | **Apply Principle of Least Privilege (PoLP) & RBAC** via periodic access reviews and removal of unnecessary admin rights. | All IT & warehouse systems | NIST `PR.AC-4` | `30–60 Days` |
| **P2 — Short-Term** | **Establish PCI DSS & GDPR Compliance Programs** (data inventory, retention/minimization policies, privacy notices, and breach notification workflow). | Online store & customer DB | PCI DSS, GDPR | `30–60 Days` |
| **P3 — Medium-Term** | **Develop and Test a Formal DRP / BCP** incorporating automated encrypted off-site backups and defined RTO/RPO targets. | Physical site, DB, E-commerce | NIST `RC.RP-1` | `60–90 Days` |
