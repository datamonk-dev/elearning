The network is the nervous system of any modern application. It is the fabric that connects your servers, your users, and the internet. All data—from user credentials to proprietary source code—travels across it. Consequently, the network is a primary battleground for cybersecurity. To defend a network, you must first understand its language and its architecture. This module is not a comprehensive networking course; it is a focused primer on networking fundamentals viewed through the critical lens of a security architect. For DataMonk, understanding the flow of traffic to and from their cloud infrastructure is a prerequisite for securing it.

## 1. The Network Models: A  Framework for Defense
To reason about network security, we need a mental model. The OSI and TCP/IP models provide a structured way to think about the complex series of events that occur when data moves from one point to another. For a security professional, these are not academic exercises to be memorized; they are diagnostic frameworks for understanding where different attacks occur and where different defenses must be placed.

### 1.1. The OSI and TCP/IP Models
- **The OSI Model (Open Systems Interconnection):** A 7-layer conceptual model that standardizes the functions of a telecommunication or computing system. It is the detailed, theoretical blueprint.
- **The TCP/IP Model:** A more practical, 4-layer model that is the foundation of the modern internet. This is the model we work with in the real world.


The true value for a security architect is in mapping security technologies to these layers:

| Layer | TCP/IP Layer        | Function                                          | Attacks                                     | Security Controls                                      |
|-------|---------------------|---------------------------------------------------|---------------------------------------------|--------------------------------------------------------|
| 7     | Application          | User-facing protocols (HTTP, FTP, SMTP)          | SQL Injection, XSS, Malware                 | Web Application Firewall (WAF), Antivirus              |
| 6     | Presentation (Part of App) | Data formatting, encryption (SSL/TLS)        | SSL Stripping, Protocol Downgrades          | Certificate Pinning, Strong Cipher Suites             |
| 5     | Session (Part of App)      | Manages connections between applications     | Session Hijacking                           | Secure Cookies, Token-based Authentication            |
| 4     | Transport           | Provides reliable data transfer (TCP/UDP)        | Port Scanning, SYN Floods                   | Firewalls (Port-based rules), ACLs                    |
| 3     | Network (Internet)  | Moves packets between networks (IP)              | IP Spoofing, DDoS, Routing Attacks          | Firewalls (IP-based rules), Routers with ACLs         |
| 2     | Data Link (Link/Network Access) | Moves frames on a local network (MAC Addresses) | ARP Spoofing, MAC Flooding              | Port Security on Switches, VLANs, 802.1X Authentication |
| 1     | Physical (Link/Network Access)   | Transmits raw bits over a medium (cables, radio) | Wiretapping, Physical Tampering        | Physical Access Controls (from Module 2)              |


**Rahul's Pro-Tip:** When investigating an incident, thinking in layers is crucial. Is the firewall blocking the right port (Layer 4)? Or is the attack happening over a legitimate, open port using malicious HTTP traffic, meaning you need a Layer 7 control like a WAF? This layered logic is fundamental to network defense.

## 2. Core Protocols and Addressing
At the heart of the TCP/IP model are the protocols that handle addressing and data transport. A deep understanding of these is not optional.

### 2.1. IP Addressing (IPv4 & IPv6)
An **IP address** is a unique logical address assigned to every device on a network. It's how packets are routed from a source to a destination across the internet.

- **IPv4:** The legacy 32-bit address format (e.g., `192.168.1.10`). The world has effectively run out of available IPv4 addresses.
  
- **IPv6:** The modern 128-bit address format (e.g., `2001:0db8:85a3:0000:0000:8a2e:0370:7334`). Its adoption is slow but accelerating.
- **Security Implication:** DataMonk's infrastructure must be **dual-stack**, meaning it can communicate using both IPv4 and IPv6. Attackers know that many organizations focus their security monitoring on their IPv4 traffic, leaving IPv6 as a potential blind spot. Your security policies, firewall rules, and logging must be applied consistently to both protocols.


### 2.2. TCP & UDP: The Workhorses of the Transport Layer
Once a packet has an IP address to go to, the Transport Layer needs to decide how to send it. This is handled primarily by two protocols: TCP and UDP. A port is a number (0-65535) that acts as a logical doorway on a server, directing traffic to a specific application. Port 443 is for HTTPS, port 22 is for SSH, etc.

- **TCP (Transmission Control Protocol):** The "reliable" protocol. It establishes a formal connection using a **three-way handshake** (`SYN`, `SYN-ACK`, `ACK`) before sending any data, and it ensures every packet is received in the correct order.
  - **Analogy:** Sending a package via a registered courier service that requires a signature upon receipt.
  - **Use Cases:** Web Browse (HTTP/HTTPS), email (SMTP), file transfers (FTP/SFTP).

- **UDP (User Datagram Protocol):** The "unreliable" or "fire-and-forget" protocol. It sends packets without establishing a connection or guaranteeing delivery. It is extremely fast and has very low overhead.
  - **Analogy:** Dropping a letter in a postbox. It will probably get there, but there's no confirmation.
  - **Use Cases:** DNS lookups, video/audio streaming, online gaming.

**Rahul's Pro-Tip:** A core function of a network firewall is to act as a traffic cop for TCP and UDP ports. The most fundamental security posture is default-deny. This means all 65,535 ports are blocked by default, and you only open the specific ports required for legitimate business traffic. For DataMonk's web server, you would only open port 443 (for HTTPS) and maybe port 22 (for SSH administration, but only from trusted IP addresses). All other ports are closed.

## 3. Securing Wireless Networks
Wireless networks are a significant risk because their physical medium is the open air, making them susceptible to eavesdropping and attack from a distance. The security of DataMonk's internal office Wi-Fi is critical to protecting their intellectual property.

### 3.1. Wi-Fi Security Protocols
- **WEP & WPA:** Obsolete and insecure. If you see these, you have a critical vulnerability.
  
- **WPA2 (Wi-Fi Protected Access 2):** Was the long-time standard but has known vulnerabilities (like the KRACK attack).
- **WPA3 (Wi-Fi Protected Access 3):** The current security standard. It offers more robust protection against password guessing and provides stronger encryption. All new infrastructure, like DataMonk's, must use WPA3.

### 3.2. Authentication Methods: Personal vs. Enterprise
- **WPA3-Personal:** Uses a single Pre-Shared Key (PSK)—the "Wi-Fi password"—for everyone. This is acceptable for a home network but is a major security risk in a corporate environment. If an employee leaves, their laptop is stolen, or the key is compromised, you must change the key on every single device in the company.
- **WPA3-Enterprise:** This is the required standard for any business. It does not use a shared password. Instead, each user authenticates with their unique corporate credentials (username and password) via the **802.1X protocol**, typically checked against a central **RADIUS** server. This provides:
  - **Individual Accountability:** You know exactly who is on your network.
  - **Easy Revocation:** If an employee leaves, you simply disable their account, and their network access is instantly revoked without affecting anyone else.

**Rahul's Pro-Tip:** Always implement a **Guest Wi-Fi network**. This network must be completely segregated from your internal corporate network using VLANs. It should grant access to the internet only. A visitor or a compromised personal device on the guest network should have absolutely no ability to see or communicate with DataMonk's internal servers or developer workstations.