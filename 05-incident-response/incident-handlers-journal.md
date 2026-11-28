# Incident Handler's Journal — SIEM & Wireshark Investigation

**Course:** Course 6 — *Sound the Alarm: Detection and Response*  
**Framework:** NIST SP 800-61 (Preparation, Detection & Analysis, Containment/Eradication/Recovery, Post-Incident)  
**Status:** `Upcoming`  

---

## 1. Executive Summary

> **[Placeholder — Summarize the security incident, detection source, timeline, and containment outcome]**  
> This Incident Handler's Journal documents the triage, investigation, and containment recommendations for a security alert detected through SIEM telemetry and corroborated via Wireshark packet capture inspection. Using structured documentation (the **5 W's**: *Who, What, When, Where, Why*), all Indicators of Compromise (IoCs) and investigative steps are recorded for escalation and post-incident review.

* **Incident ID:** `[INC-YYYY-XXXX]`
* **Severity Classification:** `[Critical / High / Medium / Low]`
* **Incident Category:** `[e.g., Unauthorized Access / Malware Beaconing / Brute Force / Data Exfiltration]`
* **Disposition:** `[True Positive / False Positive / Escalated to Tier 2]`

---

## 2. Scenario & Scope

* **Alert Trigger Source:** `[e.g., SIEM Correlation Rule / Suricata IDS Signature]`
* **Affected Assets / Scope:**
  * **Source IP(s):** `[Insert Source IP]`
  * **Destination IP(s) / Host(s):** `[Insert Destination IP / Hostname]`
  * **Impacted User Account(s):** `[Insert Username(s)]`
* **Investigation Window:** `[YYYY-MM-DD HH:MM UTC – YYYY-MM-DD HH:MM UTC]`

---

## 3. Methodology & Tools Used

* **SIEM Analysis:** Log correlation, event timeline reconstruction, anomaly filtering
* **Network Forensics:** **Wireshark** (Display filters, *Follow TCP/HTTP Stream*, protocol hierarchy, endpoint statistics)
* **Documentation Standard:** Incident Handler's Journal capturing **5 W's** (*Who, What, When, Where, Why*) and verifiable **Indicators of Compromise (IoCs)**

---

## 4. Findings & Analysis

### 4.1 Incident Handler's Journal Entries

#### Entry 1 — Initial Alert Triage (SIEM)
* **Date / Time (UTC):** `[YYYY-MM-DD HH:MM]`
* **Who:** `[Threat actor IP / compromised account / reporting analyst]`
* **What:** `[Describe the alert triggered in the SIEM — e.g., multiple failed logins followed by success, or outbound C2 alert]`
* **When:** `[Exact timestamp(s) of initial suspicious events]`
* **Where:** `[Affected workstation, server, subnet, or cloud asset]`
* **Why / Initial Assessment:** `[Explain why the activity is anomalous and requires packet-level verification]`

#### Entry 2 — Deep Packet Inspection (Wireshark)
* **Date / Time (UTC):** `[YYYY-MM-DD HH:MM]`
* **Display Filter(s) Used:**
  ```text
  [e.g., ip.addr == x.x.x.x && (http || dns || tcp.flags.syn == 1)]
  ```
* **Observed Packet Behavior:** `[Describe payload details, malicious HTTP GET/POST, suspicious DNS queries, or executable transfers]`
* **Evidence / Stream Summary:**
  > `[Placeholder: Paste sanitized Wireshark stream excerpt or packet summary]`

### 4.2 Indicators of Compromise (IoCs)

| IoC Type | Indicator Value | Context / Observation | Confidence |
| :--- | :--- | :--- | :--- |
| **IP Address** | `[e.g., 203.0.113.x]` | `[External source initiating suspicious traffic]` | `[High / Medium]` |
| **Domain / URL** | `[e.g., malicious-domain.example]` | `[Observed in DNS / HTTP host header]` | `[High / Medium]` |
| **File Hash (SHA-256)** | `[Insert Hash if applicable]` | `[Extracted payload / artifact]` | `[High / Medium]` |
| **User / Process** | `[Insert Account or Process Name]` | `[Anomalous execution or login]` | `[Medium]` |

---

## 5. Remediation & Recommendations

### 5.1 Containment, Eradication & Recovery
* **Containment:** `[e.g., Isolate affected host from network; block malicious IoC IPs/domains at firewall and proxy]`
* **Eradication:** `[e.g., Terminate malicious processes, remove unauthorized persistence mechanisms, reset compromised credentials]`
* **Recovery:** `[e.g., Restore from clean verified backup, re-image endpoint, monitor closely for 72 hours]`

### 5.2 Post-Incident Lessons Learned
* **Detection Tuning:** `[e.g., Refine SIEM correlation rule to alert earlier on observed TTPs]`
* **Preventive Hardening:** `[e.g., Enforce MFA, tighten egress firewall rules, update IDS signatures]`
