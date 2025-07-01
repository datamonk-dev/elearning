Having mapped the terrain in Module 3, we now build our fortifications. Understanding how a network functions is the prerequisite to defending it. This module focuses on the active practice of network defense: identifying the adversaries who travel on your network and deploying the architecture and technologies designed to stop them. For DataMonk, this is about moving from a reactive to a proactive security posture, building a defense that can withstand active attacks against their cloud platform and internal network.

## 1. Know Your Enemy: Common Network Threats
Effective defense begins with threat intelligence. You cannot defend against an attack you do not understand. While the list of threats is ever-evolving, several classes of attacks have been staples of network warfare for years.

### 1.1. Malware (Malicious Software)
This is a broad category of software designed to infiltrate or damage a computer system without the owner's consent.

- **Virus:** A piece of code that attaches itself to a legitimate program. It requires user interaction (like running the infected program) to spread.
- **Worm:** A standalone piece of malware that can replicate and propagate across the network automatically, without any user interaction. The **2003 SQL Slammer worm** is a classic example; it infected over 75,000 servers in ten minutes by exploiting a single vulnerability, demonstrating the devastating speed of a network worm.
- **Trojan:** Malware disguised as legitimate software. An employee at DataMonk might download a "free" version of a premium software development tool from an untrusted site, which, when run, functions as expected but also installs a backdoor for an attacker.

### 1.2. Denial-of-Service (DoS) Attacks
The goal of a DoS attack is not to steal data, but to make a service unavailable to its legitimate users by overwhelming it with traffic or requests.

- **DoS vs. DDoS:** A DoS attack originates from a single source. A **Distributed Denial-of-Service (DDoS)** attack originates from thousands or millions of compromised devices—a botnet—making it far more powerful and difficult to block.
- **Real-World Impact:** The 2016 Dyn DDoS attack was a landmark event. The Mirai botnet, composed of unsecured IoT devices like webcams and printers, was used to flood the DNS provider Dyn with traffic. This made major websites like Twitter, Reddit, GitHub, and CNN unavailable for hours, demonstrating how critical infrastructure can be targeted and how insecure consumer devices can be weaponized.

### 1.3. Man-in-the-Middle (MITM) Attacks
Now more commonly called an On-Path Attack, the adversary secretly positions themselves between two communicating parties, allowing them to intercept, read, and even modify the traffic. A common scenario is an attacker setting up a rogue Wi-Fi access point in a public place (e.g., "Airport_Free_WiFi"). When a user connects, all their traffic passes through the attacker's laptop. The primary defense against MITM attacks is end-to-end encryption like **TLS (HTTPS)**, which makes the intercepted data unreadable.

### 1.4. Advanced Threats
- **Side-Channel Attacks:** A sophisticated attack where the adversary gains information not by breaking the encryption or directly accessing the data, but by observing the indirect effects of the system's operation, such as its power consumption, processing time, or electromagnetic emissions. The Spectre and Meltdown vulnerabilities that affected nearly every modern CPU from 2018 onwards were prime examples of side-channel attacks, proving that threats exist at the deepest levels of our hardware.

## 2. The Security Arsenal: Detection and Prevention Tools
To combat these threats, we deploy a range of specialized security technologies. Each has a specific role to play in our layered defense.

- **Antivirus/Anti-malware:** This is essential software that runs on endpoints (laptops, servers). Modern solutions use **signature-based detection** (identifying known malware files) and **heuristic/behavioral analysis** (identifying suspicious actions characteristic of new, unknown malware).
- **Firewalls:** The most fundamental network security tool. Modern stateful firewalls go beyond simple IP and port blocking by tracking the state of active connections, allowing them to make more intelligent decisions about what traffic is legitimate.
- **Intrusion Detection Systems (IDS) & Intrusion Prevention Systems (IPS):**
  - **IDS (The Alarm):** An IDS is a passive monitoring system. It inspects network traffic and, if it detects a known attack signature or anomalous behavior, it generates an alert. It does not stop the attack.
  - **IPS (The Guard):** An IPS is an active, in-line system. It inspects traffic and can actively block or drop packets that it identifies as malicious, preventing the attack from reaching its target.
  - **NIDS/HIDS:** These systems can be Network-based (a **NIDS** appliance monitoring a whole network segment) or Host-based (a **HIDS** agent monitoring a single machine). A robust strategy for DataMonk involves using a cloud-native NIPS service to protect their network perimeter and HIDS agents on their critical servers.

## 3. Secure Network Design: An Architectural Approach
Tools alone are not enough. A secure network is the result of a deliberate, strategic design built on core principles of isolation and containment.

### 3.1. Defense in Depth
This is the core philosophy. Security must be layered. The assumption is that any single control can and will fail. By layering controls, an attacker who bypasses the firewall is then faced with an IPS, and if they bypass the IPS, they are met with a hardened server with a HIDS agent.

### 3.2. Network Segmentation
This is the practice of breaking a large, flat network into smaller, isolated segments. This is crucial for containing breaches. If an attacker compromises a server in one segment, they cannot easily move laterally to attack servers in another segment.

- **DMZ (Demilitarized Zone):** A buffer network placed between the untrusted internet and the trusted internal network. Public-facing servers, like DataMonk's web servers and API gateways, reside in the DMZ. They are accessible from the internet, but they have no direct access to the highly-secured internal network where databases and source code repositories are stored.
  
- **VLANs (Virtual LANs):** A mechanism for segmenting a physical network into multiple logical networks. In the DataMonk office, the corporate, guest, and IoT (e.g., smart TVs, printers) networks must be on separate VLANs. A compromised smart TV on the IoT VLAN should have no possible network path to a developer's workstation on the corporate VLAN.
- **Micro-segmentation:** A modern, granular "Zero Trust" approach where security policies are applied directly to individual workloads or applications, regardless of their network location. It can restrict communication so that only `WebApp-A `can talk to `Database-B`, and all other traffic is denied by default.

### 3.3. Network Access Control (NAC)
NAC solutions act as a bouncer for your network. Before a device is allowed to connect, the NAC system inspects it for policy compliance. Is it a known corporate asset? Is the operating system fully patched? Is the antivirus software running and up to date? If the device fails this health check, it can be denied access or shunted to a quarantined "remediation" network until its security issues are fixed.

### 3.4. Virtual Private Networks (VPNs)
A VPN creates a secure, encrypted tunnel over an untrusted public network like the internet.

- **Remote Access VPN:** Used by DataMonk employees working from home to securely connect to the internal office network as if they were physically there.
- **Site-to-Site VPN:** Used to create a permanent, secure connection between two networks, such as between the DataMonk office and their private cloud environment in AWS or Azure.
