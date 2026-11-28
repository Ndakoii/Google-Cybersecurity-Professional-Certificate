# Security Risk & Controls Audit — Botium Toys

**Course:** Course 2 — *Play It Safe: Manage Security Risks*  
**Framework:** NIST Cybersecurity Framework (CSF)  
**Status:** `In Progress`  

---

## 1. Executive Summary

> **[Placeholder — Summarize the overall audit outcome in 3–5 sentences]**  
> This security audit evaluates the current cybersecurity posture, control maturity, and compliance gaps of **Botium Toys**, an international retail business handling customer PII and payment card transactions. Using the **NIST Cybersecurity Framework (CSF)** and core risk management principles, this assessment identifies missing technical and administrative controls and outlines prioritized remediation actions to reduce organizational risk.

* **Overall Risk Posture:** `[High / Medium-High / Medium — Update after lab completion]`
* **Primary Compliance Drivers:** `[e.g., PCI DSS, GDPR, SOC 2]`
* **Top Critical Gaps Identified:** `[e.g., Lack of least privilege, missing encryption at rest, unmonitored logs]`

---

## 2. Scenario & Scope

### 2.1 Organizational Context
* **Target Organization:** Botium Toys
* **Industry:** E-commerce / Retail (Toy Manufacturing & Online Sales)
* **Critical Assets in Scope:**
  * Customer Personally Identifiable Information (PII)
  * Payment Card Industry (PCI) / Financial Transaction Data
  * Point-of-Sale (POS) Systems, Internal Workstations, and E-commerce Storefront
  * Vendor & Employee Account Credentials

### 2.2 Audit Scope & Objectives
* Evaluate existing administrative, technical, and physical controls against industry standards.
* Assess alignment with the **CIA Triad** (Confidentiality, Integrity, Availability).
* Identify compliance gaps and recommend actionable security controls mapped to the NIST CSF functions.

---

## 3. Methodology & Tools Used

* **Framework:** NIST Cybersecurity Framework (CSF) — *Identify, Protect, Detect, Respond, Recover*
* **Risk Assessment Model:** Asset-Threat-Vulnerability mapping & qualitative risk scoring (`Low`, `Medium`, `High`, `Critical`)
* **Compliance Checklists:** Controls & Compliance Assessment Checklist, PCI DSS / GDPR baseline considerations
* **Documentation Artifacts:** Controls Assessment Matrix, Security Audit Report

---

## 4. Findings & Analysis

### 4.1 Security Controls Assessment Matrix

| Control Category | Current Control Status | NIST CSF Function | Gap / Vulnerability Identified | Risk Severity |
| :--- | :--- | :--- | :--- | :--- |
| **Access Control & Least Privilege** | `[Implemented / Partial / Missing]` | Protect (`PR.AC`) | `[e.g., Shared accounts or excessive admin privileges]` | `[High / Critical]` |
| **Data Encryption (At Rest / In Transit)** | `[Implemented / Partial / Missing]` | Protect (`PR.DS`) | `[e.g., Unencrypted customer database or legacy TLS]` | `[High]` |
| **Password Policy & MFA** | `[Implemented / Partial / Missing]` | Protect (`PR.AC`) | `[e.g., Multi-factor authentication not enforced]` | `[High]` |
| **Network Segmentation & Firewall** | `[Implemented / Partial / Missing]` | Protect (`PR.AC`) | `[e.g., Flat network between POS and corporate Wi-Fi]` | `[Medium / High]` |
| **Security Monitoring & Logging (SIEM)** | `[Implemented / Partial / Missing]` | Detect (`DE.CM`) | `[e.g., Centralized log collection not configured]` | `[Medium]` |
| **Incident Response & Recovery Plan** | `[Implemented / Partial / Missing]` | Respond / Recover | `[e.g., No formal IR playbook or backup verification]` | `[Medium]` |
| **Legacy Systems & Patch Management** | `[Implemented / Partial / Missing]` | Identify / Protect | `[e.g., Outdated OS/software versions on workstations]` | `[High]` |

### 4.2 Detailed Risk Observations
1. **[Finding 1 Title — e.g., Absence of Principle of Least Privilege]**
   * **Observation:** `[Describe exact finding from the Botium Toys scenario]`
   * **Business Impact:** `[Explain potential impact on Confidentiality, Integrity, or Availability]`
2. **[Finding 2 Title — e.g., Insufficient Data Protection & PCI DSS Exposure]**
   * **Observation:** `[Describe exact finding from the Botium Toys scenario]`
   * **Business Impact:** `[Explain regulatory fines, breach exposure, or operational downtime]`
3. **[Finding 3 Title — e.g., Lack of Centralized Detection & Incident Readiness]**
   * **Observation:** `[Describe exact finding from the Botium Toys scenario]`
   * **Business Impact:** `[Explain increased Mean Time to Detect (MTTD) and Mean Time to Respond (MTTR)]`

---

## 5. Remediation & Recommendations

| Priority | Recommendation | NIST CSF Mapping | Target Timeline | Expected Risk Reduction |
| :--- | :--- | :--- | :--- | :--- |
| **P1 — Immediate** | `[e.g., Enforce MFA and implement Role-Based Access Control (RBAC)]` | `PR.AC` | `0–30 Days` | Reduces unauthorized access & account compromise risk |
| **P1 — Immediate** | `[e.g., Encrypt sensitive PII/PCI data at rest and enforce TLS 1.2+]` | `PR.DS` | `0–30 Days` | Protects data confidentiality and supports PCI DSS/GDPR |
| **P2 — Short-Term** | `[e.g., Deploy centralized logging/SIEM and firewall rule hardening]` | `DE.CM`, `PR.PT` | `30–60 Days` | Improves visibility and early anomaly detection |
| **P3 — Medium-Term** | `[e.g., Establish formal IR playbook, disaster recovery backups, and employee training]` | `RS.RP`, `RC.RP`, `PR.AT` | `60–90 Days` | Minimizes breach impact and ensures business continuity |

---

## 6. References
* [NIST Cybersecurity Framework (CSF)](https://www.nist.gov/cyberframework)
* Course 2 Lab Artifacts: *Botium Toys Internal IT Security Controls & Compliance Checklist*
