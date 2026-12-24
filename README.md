# 🛡️ Google Cybersecurity Professional Certificate — Portfolio

[![Google Cybersecurity](https://img.shields.io/badge/Google-Cybersecurity%20Professional%20Certificate-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://www.coursera.org/professional-certificates/google-cybersecurity)
![NIST CSF](https://img.shields.io/badge/Framework-NIST%20CSF-0A2540?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-22C55E?style=for-the-badge)

A structured technical portfolio showcasing hands-on security audits, network traffic investigations, Linux/SQL administration labs, vulnerability assessments, incident response documentation, and Python security automation developed throughout the **Google Cybersecurity Professional Certificate** (9-Course Specialization).

> **Live demo:** [Threat Assessment App](https://ndakoii.github.io/Google-Cybersecurity-Professional-Certificate/07-cybersecurity-job-preparation/ai-app-deployment/threat-assessment-app/) — a client-side log triage tool built in this portfolio (no backend, synthetic data only). Test logs: [sample-logs.txt](./07-cybersecurity-job-preparation/ai-app-deployment/threat-assessment-app/sample-logs.txt).

---

## 🎓 Verified Credential

<p align="center">
  <a href="https://www.coursera.org/account/accomplishments/specialization/LJSOR86U7EI6" target="_blank">
    <img src="./assets/google-cybersecurity-certificate.jpg" alt="Google Cybersecurity Professional Certificate" width="650" />
  </a>
  <br />
  <sub>Google Cybersecurity Professional Certificate · Issued via Coursera · <a href="https://www.coursera.org/account/accomplishments/specialization/LJSOR86U7EI6" target="_blank">Verify credential</a></sub>
</p>

---

## 🛠️ Core Competencies & Technical Stack

![Linux](https://img.shields.io/badge/Linux-Bash%20CLI-FCC624?style=flat-square&logo=linux&logoColor=black)
![SQL](https://img.shields.io/badge/SQL-Security%20Queries-336791?style=flat-square&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-Automation-3776AB?style=flat-square&logo=python&logoColor=white)
![Wireshark](https://img.shields.io/badge/Wireshark-Packet%20Analysis-1679A7?style=flat-square&logo=wireshark&logoColor=white)
![tcpdump](https://img.shields.io/badge/tcpdump-CLI%20Capture-1F2937?style=flat-square)
![SIEM](https://img.shields.io/badge/SIEM-Log%20Analysis-DC2626?style=flat-square)

* **Governance, Risk & Compliance (GRC):** NIST Cybersecurity Framework (CSF), Risk Assessment, Security Controls & Audit Reporting, Asset Classification
* **Network Security & Packet Analysis:** `tcpdump`, Wireshark, TCP/IP, DNS, UDP, ICMP, HTTP/HTTPS, Intrusion & Attack Analysis (Sniffing, DoS/DDoS, IP Spoofing)
* **Systems & Database Security:** Linux Bash CLI, File & Directory Permissions (`chmod`, `chown`), User/Group Access Control, SQL Log & Inventory Investigations (`SELECT`, `WHERE`, `JOIN`)
* **Vulnerability Management & Incident Response:** CVE/CVSS Evaluation, Threat Modeling, SIEM Alert Triage, Incident Handler's Journal (NIST SP 800-61)
* **Security Automation:** Python File I/O, String/List Parsing, Automated Access Control List (`allow_list.txt`) Maintenance

---

## 📂 Projects Index

> **Bilingual Reports:** Completed lab reports are written in a **bilingual format** — full industry-standard English technical report followed by a complete Vietnamese translation (`Anh - Việt`).

| # | Project / Artifact | Course | Domain | Key Tools & Concepts | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 01 | [Security Risk & Controls Audit — Botium Toys](./01-security-audits/botium-toys-audit.md) *(EN/VI)* | Course 2 | Risk & Compliance | NIST CSF, PCI DSS, GDPR, Security Controls | ✅ Completed |
| 02 | [DNS & ICMP Incident Analysis (`www.yummyrecipesforme.com`)](./02-network-analysis/dns-icmp-incident-analysis.md) *(EN/VI)* | Course 3 (Mod 3) | Network Security | `tcpdump`, DNS, UDP, ICMP | ✅ Completed |
| 03 | [Network Attack Analysis — Travel Agency SYN Flood (DoS)](./02-network-analysis/network-attacks-analysis.md) *(EN/VI)* | Course 3 (Mod 3) | Threat Analysis | Wireshark, TCP SYN Flood, DoS, IP Spoofing | ✅ Completed |
| 04 | [NIST CSF Incident Report — ICMP Flood DoS (Multimedia Agency)](./02-network-analysis/nist-csf-icmp-dos-incident-report.md) *(EN/VI)* | Course 3 (Mod 4) | Network Security & IR | NIST CSF, ICMP Flood DoS, Firewall, IDS/IPS, SIEM | ✅ Completed |
| 05 | [Linux File Permissions Audit & Least Privilege Lab](./03-linux-sql-labs/linux-file-permissions.md) *(EN/VI)* | Course 4 | System Hardening | Linux CLI (`chmod`, `ls -la`, Least Privilege) | ✅ Completed |
| 06 | [Apply Filters to SQL Queries — Security Investigation](./03-linux-sql-labs/sql-security-investigation.md) *(EN/VI)* · [SQL Script](./03-linux-sql-labs/sql-security-investigation.sql) | Course 4 | Security Analytics | SQL (`SELECT`, `WHERE`, `AND`, `OR`, `NOT`, `LIKE`) | ✅ Completed |
| 07 | [SQL Joins — Asset Reconciliation & Incident Investigation](./03-linux-sql-labs/sql-joins-investigation.md) *(EN/VI)* · [SQL Script](./03-linux-sql-labs/sql-joins-investigation.sql) | Course 4 | Security Analytics | MariaDB, SQL (`INNER`, `LEFT`, `RIGHT JOIN`) | ✅ Completed |
| 08 | [Decrypting Files with Caesar Cipher and OpenSSL (AES-256)](./04-vulnerability-management/lab-01-decrypt-encrypted-message.md) *(EN/VI)* | Course 5 | Cryptography & Data Protection | Linux CLI, `tr`, Caesar Cipher, OpenSSL (`aes-256-cbc`, PBKDF2) | ✅ Completed |
| 09 | [Creating and Comparing SHA-256 Hash Values](./04-vulnerability-management/lab-02-create-hash-values.md) *(EN/VI)* | Course 5 | File Integrity & Hashing | Linux CLI, `sha256sum`, `cmp`, Avalanche Effect | ✅ Completed |
| 10 | [Vulnerability Assessment Report — Exposed E-Commerce DB](./04-vulnerability-management/lab-03-vulnerability-assessment-report.md) *(EN/VI)* | Course 5 | Risk & Vulnerability Assessment | NIST SP 800-30 Rev. 1, CIA Triad, AAA, RBAC, VPN/MFA | ✅ Completed |
| 11 | [Threat Modeling Report — PASTA Framework (Sneaker App)](./04-vulnerability-management/lab-04-pasta-threat-model.md) *(EN/VI)* | Course 5 | Threat Modeling | PASTA (7 Stages), DFD, Attack Trees, OWASP Top 10, PKI/MFA | ✅ Completed |
| 12 | [Incident Handler's Journal — Healthcare Clinic Ransomware & Flagpro Trojan](./05-incident-detection-and-response/incident-handlers-journal.md) *(EN/VI)* | Course 6 | Incident Detection & Response | 5 W's Triage, Ransomware, Flagpro/VirusTotal, EDR/Backups | ✅ Completed |
| 13 | [Packet Capture Analysis with Wireshark (`sample.pcap`)](./05-incident-detection-and-response/wireshark-packet-analysis-lab.md) *(EN/VI)* | Course 6 (Mod 2) | Network Traffic Analysis | Wireshark, Display Filters, Ethernet/IPv4/TCP/DNS/HTTP | ✅ Completed |
| 14 | [Live Network Packet Capture & Analysis with tcpdump](./05-incident-detection-and-response/tcpdump-packet-capture-lab.md) *(EN/VI)* | Course 6 (Mod 2) | Network Traffic Analysis | `tcpdump`, `ifconfig`, `curl`, PCAP, Hex/ASCII (`-nn`, `-X`) | ✅ Completed |
| 15 | [Network Protocol Analyzers: Wireshark vs. tcpdump](./05-incident-detection-and-response/network-protocol-analyzers-comparison.md) *(EN/VI)* | Course 6 (Mod 2) | Network Traffic Analysis | Wireshark, `tcpdump`, `libpcap`, BPF, `.pcap` | ✅ Completed |
| 16 | [Suspicious File Hash Investigation with VirusTotal & Pyramid of Pain](./05-incident-detection-and-response/ioc-virustotal-investigation-lab.md) *(EN/VI)* | Course 6 (Mod 3) | Incident Detection & Verification | VirusTotal, SHA256, Pyramid of Pain, MITRE ATT&CK | ✅ Completed |
| 17 | [Phishing Incident Response Using a SOC Playbook](./05-incident-detection-and-response/phishing-playbook-response-lab.md) *(EN/VI)* | Course 6 (Mod 3) | Incident Response & SOPs | Phishing Playbook v1.0, 5 W's, VirusTotal, Tier-2 Escalation | ✅ Completed |
| 18 | [Post-Incident Final Report Review: E-Commerce Data Theft](./05-incident-detection-and-response/post-incident-final-report-review.md) *(EN/VI)* | Course 6 (Mod 3) | Post-Incident Actions | NIST IR Lifecycle, RCA, Forced Browsing, Access Control, Vulnerability Scans | ✅ Completed |
| 19 | [Examining Alerts, Logs, and Custom Rules with Suricata IDS](./05-incident-detection-and-response/suricata-alerts-and-rules-lab.md) *(EN/VI)* | Course 6 (Mod 4) | Intrusion Detection & SIEM | Suricata, IDS/IPS, Custom Rules, `eve.json`, `jq` | ✅ Completed |
| 20 | [Asset, Threat & Vulnerability Assessment](./04-vulnerability-management/lab-03-vulnerability-assessment-report.md) *(EN/VI)* | Course 5 | Vulnerability Mgmt | CVE, CVSS, Threat Modeling | ✅ Completed |
| 21 | [Incident Handler's Journal — SIEM & Wireshark](./05-incident-detection-and-response/incident-handlers-journal.md) *(EN/VI)* | Course 6 | Incident Response | SIEM Logs, Wireshark, IoC Triage | ✅ Completed |
| 22 | [Practice Writing Python Code in a Notebook Environment — Lab Report](./06-python-automation/practice-writing-python-code-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/practice-writing-python-code.ipynb) · [Python Script](./06-python-automation/practice_writing_python_code.py) | Course 7 (Mod 1) | Python Fundamentals | Python 3, Jupyter Notebook, Markdown, `print()` | ✅ Completed |
| 23 | [Assign Python Variables & Inspect Data Types — Lab Report](./06-python-automation/assign-python-variables-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/assign-python-variables.ipynb) · [Python Script](./06-python-automation/assign_python_variables.py) | Course 7 (Mod 1) | Python Fundamentals | Python 3, `str`, `list`, `int`, `bool`, `type()`, `<=` | ✅ Completed |
| 24 | [Create Conditional Statements for OS Patching & Access Control — Lab Report](./06-python-automation/create-conditional-statement-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/create-conditional-statement.ipynb) · [Python Script](./06-python-automation/create_conditional_statement.py) | Course 7 (Mod 2) | Python Control Flow | Python 3, `if`/`elif`/`else`, `in`, `and`, `or` | ✅ Completed |
| 25 | [Create Iterative Loops for Network Triage & Employee ID Generation — Lab Report](./06-python-automation/create-loops-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/create-loops.ipynb) · [Python Script](./06-python-automation/create_loops.py) | Course 7 (Mod 2) | Python Control Flow | Python 3, `for`, `while`, `range()`, `break` | ✅ Completed |
| 26 | [Define and Call Functions for Security Alerts & Allow-List Formatting — Lab Report](./06-python-automation/define-and-call-function-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/define-and-call-function.ipynb) · [Python Script](./06-python-automation/define_and_call_function.py) | Course 7 (Mod 3) | Python Functions & String Formatting | `def`, `for`, String Concatenation, Lists | ✅ Completed |
| 27 | [Create Parameterized Functions & Built-In Analysis for Login Anomaly Detection — Lab Report](./06-python-automation/create-more-functions-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/create-more-functions.ipynb) · [Python Script](./06-python-automation/create_more_functions.py) | Course 7 (Mod 3) | Python Functions & Login Anomaly Detection | `sorted()`, `max()`, Parameters, `return`, `if` | ✅ Completed |
| 28 | [String Manipulation for Employee IDs, Device IDs, and URL Parsing — Lab Report](./06-python-automation/work-with-strings-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/work-with-strings.ipynb) · [Python Script](./06-python-automation/work_with_strings.py) | Course 7 (Mod 4) | Python Strings & URL Parsing | `str()`, `len()`, `.index()`, Indexing, Slicing | ✅ Completed |
| 29 | [Develop a User & Device Verification Algorithm — Lab Report](./06-python-automation/develop-algorithm-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/develop-algorithm.ipynb) · [Python Script](./06-python-automation/develop_algorithm.py) | Course 7 (Mod 4) | Python Access Control Algorithm | Synchronized Lists, `.append()`, `.remove()`, `.index()`, Nested Conditionals | ✅ Completed |
| 30 | [Regular Expressions for Device ID Extraction & IP Log Triage — Lab Report](./06-python-automation/regex-pattern-matching-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/regex-pattern-matching.ipynb) · [Python Script](./06-python-automation/regex_pattern_matching.py) | Course 7 (Mod 4) | Python Regex & Log Triage | `re.findall()`, `\w+`, `\d{1,3}`, Loops, Conditionals | ✅ Completed |
| 31 | [Import, Parse, and Update Security Log Text Files — Lab Report](./06-python-automation/import-parse-text-file-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/import-parse-text-file.ipynb) · [Python Script](./06-python-automation/import_parse_text_file.py) | Course 7 (Mod 4) | Python File I/O & Security Logs | `with open()`, `.read()`, `.write()`, `.split()` | ✅ Completed |
| 32 | [Automated IP Allow-List Update Algorithm — Lab Report](./06-python-automation/update-allow-list-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/update-allow-list.ipynb) · [Python Script](./06-python-automation/update_allow_list.py) | Course 7 (Mod 4) | Python Access Control Automation | File I/O, `.split()`, `.join()`, `.remove()`, Functions | ✅ Completed |
| 33 | [Portfolio Activity: Update a File Through a Python Algorithm](./06-python-automation/portfolio-update-allow-list.md) *(EN/VI)* | Course 7 (Mod 4) | Healthcare Access Control | Python File I/O, IP Allow-List Automation, Algorithm Documentation | ✅ Completed |
| 34 | [Debug Python Code — Lab Report](./06-python-automation/debug-python-code-lab.md) *(EN/VI)* · [Jupyter Notebook](./06-python-automation/debug-python-code.ipynb) · [Python Script](./06-python-automation/debug_python_code.py) | Course 7 (Mod 4) | Python Debugging | Syntax Errors, Exceptions, Logic Errors, Indexing, File I/O | ✅ Completed |
| 35 | [Explore Cybersecurity Organizations & Career Alignment](./07-cybersecurity-job-preparation/explore-cybersecurity-organizations-lab.md) *(EN/VI)* | Course 8 (Mod 4) | Career Readiness & GRC | OWASP, ISC2 (CC/CISSP), CSA, Career Alignment | ✅ Completed |
| 36 | [Use Generative AI to List Common Signs of Phishing and Malware](./07-cybersecurity-job-preparation/ai-phishing-malware-guide-lab.md) *(EN/VI)* | Course 8 (AI) | Security Awareness & AI | Generative AI (Gemini), TCREI Framework, Phishing & Malware | ✅ Completed |
| 37 | [Build with AI: An App Prototype (Threat Assessment App)](./07-cybersecurity-job-preparation/ai-app-deployment/01-app-prototype-lab.md) *(EN/VI)* | Course 8 (AI) | AI App Deployment | Google AI Studio, App Planning, Threat Assessment, Vibe Coding | ✅ Completed |
| 38 | [Build with AI: A Debugged App (Threat Assessment App)](./07-cybersecurity-job-preparation/ai-app-deployment/02-debugged-app-lab.md) *(EN/VI)* | Course 8 (AI) | AI App Deployment | Google AI Studio, Debugging, Guardrails, Edge-Case Stress Testing | ✅ Completed |
| 39 | [Build with AI: A Shareable App (Threat Assessment App)](./07-cybersecurity-job-preparation/ai-app-deployment/03-shareable-app-lab.md) *(EN/VI)* | Course 8 (AI) | AI App Deployment | Google AI Studio, Onboarding UX, Share vs. Publish, Soft Launch | ✅ Completed |
| 40 | [Threat Assessment App — Live Demo](https://ndakoii.github.io/Google-Cybersecurity-Professional-Certificate/07-cybersecurity-job-preparation/ai-app-deployment/threat-assessment-app/) · [Source](./07-cybersecurity-job-preparation/ai-app-deployment/threat-assessment-app/index.html) · [Sample Logs](./07-cybersecurity-job-preparation/ai-app-deployment/threat-assessment-app/sample-logs.txt) | Course 8 (AI) | Log Triage & Secure Coding | HTML/CSS/JavaScript, Rules Engine, XSS & CSV Injection Prevention, CSP | ✅ Completed |

---

## 🎓 Certificate Curriculum Roadmap (9 Courses)

1. **Course 1:** Foundations of Cybersecurity — *Security ethics, CIA triad, core frameworks, and historical threat landscape.*
2. **Course 2:** Play It Safe: Manage Security Risks — *Risk management, NIST CSF, security audits, and SIEM concepts.* → [`01-security-audits/`](./01-security-audits/botium-toys-audit.md)
3. **Course 3:** Connect and Protect: Networks and Network Security — *Network protocols, `tcpdump`, firewalls, VPNs, and network attack vectors.* → [`02-network-analysis/`](./02-network-analysis/dns-icmp-incident-analysis.md)
4. **Course 4:** Tools of the Trade: Linux and SQL — *Linux OS administration, filesystem permissions, and SQL security investigations.* → [`03-linux-sql-labs/`](./03-linux-sql-labs/linux-file-permissions.md)
5. **Course 5:** Assets, Threats, and Vulnerabilities — *Asset classification, cryptography, NIST/CVE/CVSS vulnerability analysis, and threat modeling.* → [`04-vulnerability-management/`](./04-vulnerability-management/lab-01-decrypt-encrypted-message.md)
6. **Course 6:** Sound the Alarm: Detection and Response — *SIEM triage, Wireshark packet inspection, IDS/IPS, and incident handling.* → [`05-incident-detection-and-response/`](./05-incident-detection-and-response/incident-handlers-journal.md)
7. **Course 7:** Automate Cybersecurity Tasks with Python — *Python fundamentals, conditional control flow, iterative loops, reusable functions, string manipulation, access-control algorithms, regular expressions, file I/O, debugging, notebook-based coding, scripting for log parsing, and automated allow-list updates.* → [`06-python-automation/`](./06-python-automation/README.md) · [Practice Python](./06-python-automation/practice-writing-python-code-lab.md) · [Assign Variables](./06-python-automation/assign-python-variables-lab.md) · [Conditionals](./06-python-automation/create-conditional-statement-lab.md) · [Create Loops](./06-python-automation/create-loops-lab.md) · [Define and Call Functions (Report)](./06-python-automation/define-and-call-function-lab.md) · [Notebook](./06-python-automation/define-and-call-function.ipynb) · [Script](./06-python-automation/define_and_call_function.py) · [Create More Functions (Report)](./06-python-automation/create-more-functions-lab.md) · [Notebook](./06-python-automation/create-more-functions.ipynb) · [Script](./06-python-automation/create_more_functions.py) · [Work with Strings (Report)](./06-python-automation/work-with-strings-lab.md) · [Notebook](./06-python-automation/work-with-strings.ipynb) · [Script](./06-python-automation/work_with_strings.py) · [Develop Algorithm (Report)](./06-python-automation/develop-algorithm-lab.md) · [Notebook](./06-python-automation/develop-algorithm.ipynb) · [Script](./06-python-automation/develop_algorithm.py) · [Regex Pattern Matching (Report)](./06-python-automation/regex-pattern-matching-lab.md) · [Notebook](./06-python-automation/regex-pattern-matching.ipynb) · [Script](./06-python-automation/regex_pattern_matching.py) · [Import & Parse Text File (Report)](./06-python-automation/import-parse-text-file-lab.md) · [Notebook](./06-python-automation/import-parse-text-file.ipynb) · [Script](./06-python-automation/import_parse_text_file.py) · [Update Allow List (Report)](./06-python-automation/update-allow-list-lab.md) · [Notebook](./06-python-automation/update-allow-list.ipynb) · [Script](./06-python-automation/update_allow_list.py) · [Portfolio Activity: Update Allow List](./06-python-automation/portfolio-update-allow-list.md) · [Debug Python Code (Report)](./06-python-automation/debug-python-code-lab.md) · [Notebook](./06-python-automation/debug-python-code.ipynb) · [Script](./06-python-automation/debug_python_code.py)
8. **Course 8:** Put It to Work: Prepare for Cybersecurity Jobs — *Incident escalation, stakeholder communication, cybersecurity organizations, AI-assisted awareness guides, AI app prototyping, debugging & deployment, and technical portfolio readiness.* → [`07-cybersecurity-job-preparation/`](./07-cybersecurity-job-preparation/explore-cybersecurity-organizations-lab.md) · [AI Phishing & Malware Guide](./07-cybersecurity-job-preparation/ai-phishing-malware-guide-lab.md) · [App Prototype Lab](./07-cybersecurity-job-preparation/ai-app-deployment/01-app-prototype-lab.md) · [Debugged App Lab](./07-cybersecurity-job-preparation/ai-app-deployment/02-debugged-app-lab.md) · [Shareable App Lab](./07-cybersecurity-job-preparation/ai-app-deployment/03-shareable-app-lab.md) · [Threat Assessment App (Live Demo)](https://ndakoii.github.io/Google-Cybersecurity-Professional-Certificate/07-cybersecurity-job-preparation/ai-app-deployment/threat-assessment-app/) · [Source](./07-cybersecurity-job-preparation/ai-app-deployment/threat-assessment-app/index.html) · [Sample Logs](./07-cybersecurity-job-preparation/ai-app-deployment/threat-assessment-app/sample-logs.txt)
9. **Course 9:** Accelerate Your Job Search with AI — *AI-assisted security workflows, interview preparation, and career readiness.*

---

## 📁 Repository Structure

```text
Google-Cybersecurity-Professional-Certificate/
├── README.md
├── assets/
│   └── google-cybersecurity-certificate.jpg
├── 01-security-audits/
│   └── botium-toys-audit.md
├── 02-network-analysis/
│   ├── dns-icmp-incident-analysis.md
│   ├── network-attacks-analysis.md
│   └── nist-csf-icmp-dos-incident-report.md
├── 03-linux-sql-labs/
│   ├── linux-file-permissions.md
│   ├── sql-joins-investigation.md
│   ├── sql-joins-investigation.sql
│   ├── sql-security-investigation.md
│   └── sql-security-investigation.sql
├── 04-vulnerability-management/
│   ├── lab-01-decrypt-encrypted-message.md
│   ├── lab-02-create-hash-values.md
│   ├── lab-03-vulnerability-assessment-report.md
│   ├── lab-04-pasta-threat-model.md
│   └── vulnerability-assessment.md
├── 05-incident-detection-and-response/
│   ├── incident-handlers-journal.md
│   ├── ioc-virustotal-investigation-lab.md
│   ├── network-protocol-analyzers-comparison.md
│   ├── post-incident-final-report-review.md
│   ├── phishing-playbook-response-lab.md
│   ├── suricata-alerts-and-rules-lab.md
│   ├── tcpdump-packet-capture-lab.md
│   └── wireshark-packet-analysis-lab.md
├── 06-python-automation/
    ├── README.md
    ├── assign-python-variables-lab.md
    ├── assign-python-variables.ipynb
    ├── assign_python_variables.py
    ├── create-conditional-statement-lab.md
    ├── create-conditional-statement.ipynb
    ├── create_conditional_statement.py
    ├── create-loops-lab.md
    ├── create-loops.ipynb
    ├── create_loops.py
    ├── create-more-functions-lab.md
    ├── create-more-functions.ipynb
    ├── create_more_functions.py
    ├── work-with-strings-lab.md
    ├── work-with-strings.ipynb
    ├── work_with_strings.py
    ├── develop-algorithm-lab.md
    ├── develop-algorithm.ipynb
    ├── develop_algorithm.py
    ├── regex-pattern-matching-lab.md
    ├── regex-pattern-matching.ipynb
    ├── regex_pattern_matching.py
    ├── import-parse-text-file-lab.md
    ├── import-parse-text-file.ipynb
    ├── import_parse_text_file.py
    ├── define-and-call-function-lab.md
    ├── define-and-call-function.ipynb
    ├── define_and_call_function.py
    ├── practice-writing-python-code-lab.md
    ├── practice-writing-python-code.ipynb
    ├── practice_writing_python_code.py
    ├── portfolio-update-allow-list.md
    ├── update-allow-list-lab.md
    ├── update-allow-list.ipynb
    ├── update_allow_list.py
    ├── debug-python-code-lab.md
    ├── debug-python-code.ipynb
    └── debug_python_code.py
└── 07-cybersecurity-job-preparation/
    ├── ai-app-deployment/
    │   ├── 01-app-prototype-lab.md
    │   ├── 02-debugged-app-lab.md
    │   ├── 03-shareable-app-lab.md
    │   └── threat-assessment-app/
    │       ├── index.html
    │       ├── sample-logs.txt
    │       ├── assets/
    │       └── tests/engine.test.mjs
    ├── ai-phishing-malware-guide-lab.md
    └── explore-cybersecurity-organizations-lab.md
```

---

## 📫 Author & Contact

* **Author:** Khôi Đình Anh Nguyễn ([`@Ndakoii`](https://github.com/Ndakoii))
* **Credential Track:** Google Cybersecurity Professional Certificate (9-Course Specialization)
* **Repository:** [Ndakoii/Google-Cybersecurity-Professional-Certificate](https://github.com/Ndakoii/Google-Cybersecurity-Professional-Certificate)
