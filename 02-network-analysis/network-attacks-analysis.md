# Network Attacks Analysis — Packet Sniffing, DoS/DDoS, and IP Spoofing

**Course:** Course 3 — *Connect and Protect: Networks and Network Security* (Module 3)  
**Focus Areas:** Traffic Interception, Availability Attacks, Network Layer Impersonation  
**Status:** `In Progress`  

---

## 1. Executive Summary

> **[Placeholder — Summarize the three network attack vectors analyzed and their defensive mitigations]**  
> This technical analysis examines three foundational network attack techniques: **Packet Sniffing**, **Denial of Service / Distributed Denial of Service (DoS/DDoS)**, and **IP Spoofing**. For each attack vector, this report documents the underlying protocol mechanics, CIA Triad impact, observable network indicators, and layered countermeasures required to harden enterprise network infrastructure.

---

## 2. Scenario & Scope

* **Scope:** Analysis of Layer 2–Layer 4 network exploitation techniques encountered in enterprise network defense scenarios.
* **Primary Threat Categories:**
  1. **Confidentiality Threat:** Passive & active traffic interception (**Packet Sniffing**)
  2. **Availability Threat:** Resource exhaustion & bandwidth saturation (**DoS / DDoS**)
  3. **Integrity / Authentication Threat:** Source address falsification (**IP Spoofing**)

---

## 3. Methodology & Tools Used

* **Frameworks & Models:** CIA Triad, OSI Model (Layers 2–4), TCP/IP Protocol Suite, Defense-in-Depth
* **Analytical Tools:** `tcpdump`, Wireshark packet inspection concepts, Firewall & IDS/IPS rule logic
* **Evaluation Criteria:** Attack Mechanism → Network Indicators → Impact → Countermeasures

---

## 4. Findings & Analysis

### 4.1 Attack Vector 1: Packet Sniffing
* **Mechanism:** `[Describe how attackers capture unencrypted frames/packets in transit using promiscuous mode or network taps]`
* **Passive vs. Active Sniffing:** `[Contrast passive observation on shared/wireless media vs. active techniques like ARP spoofing/MAC flooding]`
* **CIA Triad Impact:** **Confidentiality** (Primary) — exposure of plaintext credentials, session tokens, or sensitive payloads (`HTTP`, `Telnet`, `FTP`).
* **Observable Indicators / Lab Notes:**
  * `[Placeholder: Add lab findings, protocol examples, or packet capture observations]`
* **Mitigations:**
  * Enforce end-to-end encryption (`TLS 1.2/1.3`, `SSH`, `HTTPS`, `IPsec VPN`).
  * Implement switch port security, Dynamic ARP Inspection (DAI), and network segmentation.

---

### 4.2 Attack Vector 2: Denial of Service (DoS) & Distributed DoS (DDoS)
* **Mechanism:** `[Describe single-source DoS vs. botnet-driven DDoS aimed at exhausting bandwidth, CPU, or connection state tables]`
* **Common Variants:**
  * **SYN Flood:** `[Exploiting TCP 3-way handshake with half-open connections]`
  * **ICMP Flood / Smurf Attack:** `[Overwhelming target with Echo Requests or broadcast amplification]`
  * **UDP / DNS Amplification:** `[Leveraging small spoofed requests to generate large reflection payloads]`
* **CIA Triad Impact:** **Availability** (Primary) — degradation or total outage of network services.
* **Observable Indicators / Lab Notes:**
  * `[Placeholder: Add lab findings — e.g., abnormal spike in half-open SYN packets, single/distributed flood signatures]`
* **Mitigations:**
  * Deploy rate limiting, SYN cookies, and upstream DDoS scrubbing services.
  * Configure stateful firewalls and IDS/IPS anomaly thresholds.

---

### 4.3 Attack Vector 3: IP Spoofing
* **Mechanism:** `[Describe forging the source IP address field in the IPv4/IPv6 packet header to impersonate a trusted host or obscure attack origin]`
* **Common Abuse Cases:**
  * Bypassing naive IP-based Access Control Lists (ACLs)
  * Facilitating reflection/amplification DDoS attacks
  * Man-in-the-Middle / session hijacking chains
* **CIA Triad Impact:** **Integrity & Availability** — undermines trust boundaries and enables secondary attacks.
* **Observable Indicators / Lab Notes:**
  * `[Placeholder: Add lab findings — e.g., packets arriving on an external interface claiming an internal RFC 1918 source IP]`
* **Mitigations:**
  * Implement **Ingress & Egress Filtering** (BCP 38 / RFC 2827) and **Unicast Reverse Path Forwarding (uRPF)**.
  * Never rely solely on source IP addresses for authentication; enforce cryptographic identity (`TLS mutual auth`, `IPsec`, `SSH keys`).

---

## 5. Remediation & Defensive Summary

| Attack Vector | Primary CIA Impact | Key Detection Signal | Recommended Primary Control |
| :--- | :--- | :--- | :--- |
| **Packet Sniffing** | Confidentiality | Unexpected ARP changes / promiscuous NICs | Strong encryption in transit (`TLS`, `SSH`, `VPN`) |
| **DoS / DDoS** | Availability | Sudden traffic spike / half-open TCP queue exhaustion | Rate limiting, SYN cookies, DDoS mitigation & WAF |
| **IP Spoofing** | Integrity / Availability | Asymmetric routing / internal IPs arriving from WAN | Ingress/egress ACLs (BCP 38), uRPF, cryptographic auth |
