# Network Layer Incident Analysis — `www.yummyrecipesforme.com` (`tcpdump`)

**Course:** Course 3 — *Connect and Protect: Networks and Network Security* (Module 3, Activity 1)  
**Focus Areas:** `tcpdump` Packet Inspection, DNS over UDP, ICMP Diagnostics  
**Status:** `Completed`  

---

## 1. Executive Summary

This report documents a network-layer incident investigation triggered when customers and security analysts encountered `"destination port unreachable"` errors while attempting to access `www.yummyrecipesforme.com`. Analysis of the captured `tcpdump` network log revealed that at `13:24:32.192571`, client host `192.51.100.15` sent a DNS `A`-record query (Transaction ID `35084`) over **UDP port 53** to DNS server `203.0.113.2`. Rather than returning an IP address, the DNS server responded three consecutive times with **ICMP `"udp port 53 unreachable"`** error packets. Because UDP port `53` was closed or blocked on `203.0.113.2`, DNS name resolution failed before the client browser could initiate an HTTPS connection to the web server.

* **Target Domain:** `www.yummyrecipesforme.com`
* **Client IP:** `192.51.100.15`
* **DNS Server IP:** `203.0.113.2` (UDP Port `53`)
* **Observed Protocols:** `DNS`, `UDP`, `ICMP`
* **Root Cause:** DNS service on `203.0.113.2` is not listening on UDP port `53` (stopped daemon or firewall block), causing name resolution failure.

---

## 2. Scenario & Scope

### 2.1 Incident Overview
* **Reported Symptom:** Customers and internal analysts experienced web access failures accompanied by `"destination port unreachable"` diagnostics when navigating to `www.yummyrecipesforme.com`.
* **Affected Communication Path:** `192.51.100.15` (Client) ↔ `203.0.113.2` (DNS Server)
* **Scope of Investigation:**
  * Inspect `tcpdump` capture logs covering the failed connection attempt at `13:24:32.192571`
  * Trace outbound DNS query behavior (`UDP/53`) and inbound diagnostic error packets (`ICMP`)
  * Identify the root cause preventing HTTPS access to `www.yummyrecipesforme.com`

---

## 3. Methodology & Tools Used

* **Packet Capture & Analysis Tool:** `tcpdump`
* **Protocols Examined:**
  * **DNS (Domain Name System):** Application-layer name resolution translating `www.yummyrecipesforme.com` into an IPv4 address (`A` record).
  * **UDP (User Datagram Protocol):** Connectionless Transport-layer (Layer 4) protocol carrying DNS query payloads on destination port `53`.
  * **ICMP (Internet Control Message Protocol):** Network-layer (Layer 3) error-reporting protocol returning **Type 3 (Destination Unreachable), Code 3 (Port Unreachable)** when a UDP datagram arrives at a host with no process listening on the destination port.
* **Verification Utilities:** `nslookup`, `dig`, host firewall & DNS daemon status checks.

---

## 4. Findings & Analysis

### 4.1 `tcpdump` Log Evidence & Packet Sequence

```text
13:24:32.192571 IP 192.51.100.15.<ephemeral_port> > 203.0.113.2.53: 35084+ A? www.yummyrecipesforme.com.
13:24:32.xxxxxx IP 203.0.113.2 > 192.51.100.15: ICMP 203.0.113.2 udp port 53 unreachable  (x3 occurrences)
```

### 4.2 Packet-by-Packet Breakdown

| Sequence | Timestamp | Source IP | Destination IP : Port | Protocol | Key Details | Technical Interpretation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Outbound Query | `13:24:32.192571` | `192.51.100.15` | `203.0.113.2:53` | `UDP / DNS` | Query ID `35084`, `A? www.yummyrecipesforme.com.` | Client initiates an `A`-record DNS lookup to resolve the domain name prior to establishing an HTTPS session. |
| Error Responses (×3) | Immediately following query | `203.0.113.2` | `192.51.100.15` | `ICMP` | `udp port 53 unreachable` (ICMP Type 3, Code 3) | DNS server host is reachable at Layer 3, but explicitly rejects the UDP datagram because no active DNS listener is bound to port `53` (or a firewall rejects it with ICMP). Repeated retries fail identically (3 total ICMP errors). |

### 4.3 Root Cause Analysis
1. **Network Reachability Is Intact:** Receiving an ICMP response directly from `203.0.113.2` confirms that IP routing between `192.51.100.15` and `203.0.113.2` is functioning.
2. **UDP Port 53 Unreachable:** The DNS service on `203.0.113.2` is not accepting packets on UDP port `53`—either because the DNS daemon crashed/stopped, is misconfigured on the wrong interface, or a firewall rule is actively rejecting UDP/53 traffic with ICMP Port Unreachable.
3. **Impact on HTTPS Connectivity:** Because the client cannot obtain an IP address for `www.yummyrecipesforme.com`, the browser never initiates a TCP 3-way handshake or TLS/HTTPS session to the web server.

---

## 5. Remediation & Recommendations

| Priority | Action Item | Verification / Expected Outcome |
| :--- | :--- | :--- |
| **P1 — Immediate** | **Check and restart the DNS service** on `203.0.113.2` (e.g., `systemctl status named` / `bind9`) and verify it is bound to `UDP 53` (`ss -ulnp \| grep :53`). | Ensures the DNS resolver actively listens for incoming queries on port `53`. |
| **P1 — Immediate** | **Inspect and update firewall rules** protecting `203.0.113.2` to allow inbound `UDP/53` (and `TCP/53`) DNS traffic from authorized client subnets (`192.51.100.15`). | Eliminates firewall-induced `ICMP udp port 53 unreachable` errors. |
| **P1 — Immediate** | **Verify DNS resolution from the client side** using `nslookup www.yummyrecipesforme.com 203.0.113.2` or `dig @203.0.113.2 www.yummyrecipesforme.com A`. | Confirms valid `A`-record resolution and restored HTTPS website access. |
| **P2 — Long-Term** | **Configure redundant secondary DNS servers** and add SIEM alerting for `ICMP Type 3 Code 3` spikes targeting critical infrastructure ports. | Prevents single-point-of-failure DNS outages and accelerates detection. |
