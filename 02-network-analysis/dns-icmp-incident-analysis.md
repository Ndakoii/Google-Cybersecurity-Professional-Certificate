# Network Layer Incident Analysis — `www.yummyrecipesforme.com` (`tcpdump`)

**Course:** Course 3 — *Connect and Protect: Networks and Network Security* (Module 3)  
**Focus Areas:** `tcpdump` Packet Inspection, DNS over UDP, ICMP Diagnostics  
**Status:** `In Progress`  

---

## 1. Executive Summary

> **[Placeholder — Summarize the network incident and root cause in 3–5 sentences]**  
> This report documents a network-layer troubleshooting and security investigation triggered by user connectivity issues when attempting to access `www.yummyrecipesforme.com`. By inspecting packet capture logs collected via `tcpdump`, the analysis traces DNS resolution traffic over UDP (Port 53) and subsequent ICMP error responses to determine why traffic failed to reach the destination host.

* **Target Domain:** `www.yummyrecipesforme.com`
* **Observed Protocols:** `DNS`, `UDP`, `ICMP`
* **Root Cause Summary:** `[e.g., Unreachable DNS server / Port Unreachable (ICMP Type 3 Code 3) / Misconfigured local resolver]`

---

## 2. Scenario & Scope

### 2.1 Incident Overview
* **Reported Symptom:** `[e.g., Client workstation receives a timeout or connection failure when navigating to www.yummyrecipesforme.com]`
* **Affected Host / Interface:** `[e.g., Source IP / Client Hostname / Network Interface eth0]`
* **Scope of Investigation:**
  * Analyze outbound DNS query packets (`UDP` destination port `53`)
  * Inspect return traffic (`DNS` responses vs. `ICMP` error messages)
  * Identify packet-level failure points across the OSI Network (Layer 3) and Transport (Layer 4) layers

---

## 3. Methodology & Tools Used

* **Packet Capture & Analysis Tool:** `tcpdump` (CLI packet analyzer)
* **Protocols Examined:**
  * **DNS (Domain Name System):** Name-to-IP resolution requests and responses (`UDP/53`)
  * **UDP (User Datagram Protocol):** Connectionless transport layer carrying DNS payloads
  * **ICMP (Internet Control Message Protocol):** Network error reporting (e.g., *Destination Unreachable*, *Port Unreachable*, *Time Exceeded*)
* **Example `tcpdump` Inspection Commands:**
  ```bash
  # Read captured packet trace without hostname resolution
  tcpdump -nn -r capture.pcap

  # Filter specifically for DNS (port 53) or ICMP traffic
  tcpdump -nn -r capture.pcap "port 53 or icmp"
  ```

---

## 4. Findings & Analysis

### 4.1 Raw Packet Capture Excerpt
> **[Placeholder — Paste the sanitized `tcpdump` log lines from the Coursera lab]**

```text
[HH:MM:SS.xxxxxx] IP [source_ip].[port] > [dest_ip].53: [DNS query details]
[HH:MM:SS.xxxxxx] IP [dest_ip] > [source_ip]: ICMP [error type/code details]
```

### 4.2 Packet-by-Packet Breakdown

| Packet # | Timestamp | Source IP : Port | Destination IP : Port | Protocol | Key Details / Flags | Interpretation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `[00:00:00.000]` | `[Client IP:Port]` | `[DNS IP:53]` | `UDP / DNS` | `A? www.yummyrecipesforme.com.` | `[Client initiates DNS lookup]` |
| 2 | `[00:00:00.xxx]` | `[Server/Router IP]` | `[Client IP]` | `ICMP` | `[e.g., destination unreachable / port unreachable]` | `[Indicates why DNS request failed]` |
| 3 | `[00:00:00.xxx]` | `[...]` | `[...]` | `[...]` | `[...]` | `[...]` |

### 4.3 Root Cause Analysis
* **DNS & Transport Behavior:** `[Explain what happened with the UDP/53 query — did the DNS server respond, drop, or reject?]`
* **ICMP Diagnostic Signal:** `[Explain the exact ICMP Type and Code observed, e.g., Type 3 Code 3 (Port Unreachable) or Type 3 Code 1 (Host Unreachable), and what it indicates operationally]`
* **Security vs. Operational Determination:** `[State whether findings point to a configuration/service outage or malicious interference such as DNS spoofing/blocking]`

---

## 5. Remediation & Recommendations

| Priority | Action Item | Rationale |
| :--- | :--- | :--- |
| **P1 — Immediate** | `[e.g., Verify DNS service availability on target resolver / restore UDP port 53 listener]` | Restores domain name resolution for `www.yummyrecipesforme.com` |
| **P2 — Short-Term** | `[e.g., Configure redundant secondary DNS servers and verify firewall ACLs for UDP/TCP 53]` | Prevents single-point-of-failure outages |
| **P3 — Long-Term** | `[e.g., Enable DNSSEC and log DNS/ICMP anomalies in SIEM]` | Protects resolution integrity and speeds up future MTTD |
