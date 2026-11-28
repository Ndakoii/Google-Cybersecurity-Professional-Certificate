# Network Attack Analysis — Travel Agency Web Server SYN Flood (DoS)

**Course:** Course 3 — *Connect and Protect: Networks and Network Security* (Module 3, Activity 2)  
**Focus Areas:** Packet Sniffer Analysis, SYN Flood (DoS), IP Spoofing Risk, Firewall & DDoS Mitigation  
**Status:** `Completed`  

---

## 1. Executive Summary

This report analyzes a service-disrupting network attack targeting a **Travel Agency** web server hosting promotional tour packages. After automated monitoring raised a web server availability alert and both employees and customers reported `connection timeout` errors, packet-level inspection of Wireshark TCP/HTTP logs uncovered a high-volume surge of anomalous **TCP SYN** packets originating from an unknown external IP address. The traffic exhausted the server's connection capacity, confirming a **SYN Flood Denial of Service (DoS)** attack. Immediate containment (taking the server offline for recovery and blocking the offending IP) must be paired with long-term defenses—**SYN Cookies**, **Rate Limiting**, and **WAF / DDoS Mitigation / Reverse Proxy**—because attackers can easily bypass static IP blocks through **IP Spoofing**.

* **Target Asset:** Travel Agency Web Server (Tour Promotions Portal)
* **Observed Symptom:** Monitoring alert + `connection timeout` errors for employees and customers
* **Attack Classification:** **TCP SYN Flood** (Denial of Service — DoS)
* **Primary CIA Impact:** **Availability**

---

## 2. Scenario & Scope

### 2.1 Incident Overview
* **Organization:** Travel Agency
* **Trigger Event:** Network monitoring alerted on web server unresponsiveness while employees and external customers simultaneously reported `connection timeout` errors when attempting to browse tour promotions.
* **Operational Impact:** Staff could not look up tour packages for customers and online visitors could not access promotional bookings, directly halting revenue-generating operations.

### 2.2 Investigation Scope
* Analyze captured TCP/HTTP packet sniffer logs (`Wireshark`) from the affected web server window.
* Identify anomalous transport-layer handshake patterns responsible for service degradation.
* Recommend both immediate tactical containment and sustainable architectural mitigations addressing **IP Spoofing** evasion risks.

---

## 3. Methodology & Tools Used

* **Packet Sniffing & Log Inspection:** Wireshark TCP/HTTP packet capture analysis
* **Protocol Analysis:** TCP 3-Way Handshake (`SYN` → `SYN-ACK` → `ACK`) state exhaustion mechanics
* **Defensive Architecture Review:** Stateful Firewall / NGFW controls, SYN Cookies, Rate Limiting, Reverse Proxy / WAF & DDoS scrubbing

---

## 4. Findings & Analysis

### 4.1 Traffic Analysis & Attack Identification
* **Packet Sniffer Observations (Wireshark TCP/HTTP Logs):**
  * Normal HTTP/HTTPS browsing initiates a TCP 3-way handshake (`SYN` from client → `SYN-ACK` from server → `ACK` from client) followed by HTTP/TLS data transfer.
  * During the incident window, packet logs showed an overwhelming volume of **TCP `SYN`** packets flooding the web server from a single unknown source IP address without completing the 3-way handshake (`ACK` never returned or queue saturated).
* **Attack Vector Identified:** **TCP SYN Flood (Denial of Service — DoS)**.
  * By continuously sending `SYN` requests, the attacker forced the web server to allocate memory and half-open connection slots in its TCP backlog queue (`SYN_RCVD` state), leaving no capacity for legitimate employee or customer requests and resulting in `connection timeout` failures.

### 4.2 Business & Operational Impact
* **Availability Loss:** Legitimate HTTP/HTTPS sessions could not complete TCP handshakes, rendering the tour promotions portal inaccessible.
* **Business Disruption:** Travel agents were unable to retrieve tour package details for clients, causing customer dissatisfaction and lost bookings during an active promotional campaign.

### 4.3 Evasion Consideration: IP Spoofing Risk
* While blocking the single observed source IP address at the perimeter firewall provides rapid short-term relief, **management must be advised that static IP blocking is not a durable defense**.
* Attackers conducting SYN Floods routinely employ **IP Spoofing**—forging randomized or rotating source IP addresses in packet headers—rendering static IP blocklists ineffective and escalating a single-source DoS into an unmanageable spoofed/distributed flood.

---

## 5. Remediation & Recommendations

### 5.1 Immediate Containment Actions
1. **Controlled Server Recovery:** Temporarily take the overwhelmed web server offline (or drain connections) to clear the exhausted TCP half-open backlog queue and verify system health.
2. **Tactical Firewall Block:** Add an immediate deny rule on the perimeter firewall for the observed unknown source IP address while monitoring for spoofed or rotating source IPs.

### 5.2 Long-Term Defensive Controls

| Priority | Control / Mitigation | How It Mitigates SYN Flood & IP Spoofing |
| :--- | :--- | :--- |
| **P1 — Short-Term** | **Enable TCP SYN Cookies** on the web server OS / load balancer | Prevents half-open connection table exhaustion by encoding state in the initial TCP sequence number rather than allocating backlog memory prior to receiving the final `ACK`. |
| **P1 — Short-Term** | **Configure Rate Limiting & Connection Thresholds** on the Firewall / NGFW | Throttles abnormal `SYN` packet rates per second and drops abusive traffic before it reaches backend web server resources. |
| **P2 — Strategic** | **Deploy a Reverse Proxy / WAF / Cloud DDoS Mitigation Service** | Terminates client TCP handshakes at resilient edge infrastructure, absorbs volumetric floods, and shields the origin web server IP from direct exposure. |
| **P2 — Strategic** | **Enable Ingress/Egress Filtering (uRPF / BCP 38)** & Tune SIEM Alerts | Reduces spoofed packet exposure where applicable and alerts SOC teams early on anomalous `SYN`/`SYN-ACK` ratio spikes. |
