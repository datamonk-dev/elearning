# Understanding Networking Basics Before IPs

Before we explore public and private IPs, let’s understand how devices connect to each other and the internet.

## What Is a Network?

A **network** is a group of connected devices (like computers, phones, smart TVs) that share data with each other.

* **Local Network (LAN):** Devices connected in your home or office
* **Internet:** A huge network connecting millions of smaller networks worldwide

## What Is an ISP?

Your **Internet Service Provider (ISP)** is the company that gives you access to the internet (e.g., Jio, Airtel, BSNL, Comcast).

They assign your home or office a  **public IP address** , which lets you communicate with websites and other services online.

## What Is a Router?

A **router** is the device in your home that connects to the internet and lets your devices communicate.

* It creates your **local Wi-Fi**
* Assigns **private IP addresses** to your devices
* Forwards data between your devices and the internet

## What Is NAT (Network Address Translation)?

****Network Address Translation (NAT)**** is a process in which one or more local IP addresses are translated into one or more Global IP addresses and vice versa to provide Internet access to the local hosts. It also does the translation of port numbers, i.e., masks the port number of the host with another port number in the packet that will be routed to the destination. It then makes the corresponding entries of IP address and port number in the NAT table. NAT generally operates on a [router or firewall](https://www.geeksforgeeks.org/difference-between-router-and-firewall/).

![1749109117764](image/01_hosting_on_local/1749109117764.png)

---

# Network IP vs Public IP

When devices go online, they use **IP addresses** – like digital postal addresses. There are two types:

## Private IP Addresses (Network IPs)

* Used **only inside your network**
* Assigned by your **router**
* Let devices talk to each other locally (e.g., your phone and printer)
* Not visible on the internet

**Examples:**

* `192.168.1.x`
* `10.0.0.x`

**Example scenario:**

Your laptop might be `192.168.1.15`, your phone `192.168.1.22`.

## Public IP Addresses

* Assigned by your **ISP**
* Shared by all devices in your network
* Visible to the **entire internet**
* Required to access websites or online services

**Example:** `203.0.113.45`

---

## How They Work Together

Think of a building:

* **Public IP** = Street address (used by the world to reach your building)
* **Private IP** = Apartment number (used inside the building)

The **router** acts like a doorman, using **NAT** to forward messages from the street (internet) to the correct apartment (device).

---

# Try It Yourself: Run a Local Web Server

Let’s set up a simple local server to see how IPs work in real life.

---

## Step 1: Download and Install Python

Python comes with a built-in tool to run a basic web server. But first, we need to install it.

### For macOS:

1. Python 3 may already be installed. To check, open **Terminal** and type:

   bash

   python3 --version
2. If not installed, download from: [https://www.python.org/downloads/mac-osx/](https://www.python.org/downloads/mac-osx/)

### For Linux (Ubuntu/Debian):

Python 3 usually comes pre-installed. You can verify with:

bash 

python3 --version

If needed:

bash

sudo apt update

sudo apt install python3

## Step 2: Start a Local Server

Open your terminal or command prompt, go to any folder, and run:

bash

python3 -m http.server 8000

This starts a local server on port `8000`.

---

## Step 3: Find Your Private IP

### On  **Mac/Linux** :

bash 

hostname -I

You’ll see something like `192.168.1.100`

---

## Step 4: Access the Server Locally

On another device connected to the  **same Wi-Fi** :

1. Open a web browser
2. Type: `http://192.168.1.100:8000`
3. You should see your local files listed

---

## Step 5: Try External Access (It Won’t Work)

Now test with mobile data (disconnect Wi-Fi on your phone):

1. Try visiting `http://192.168.1.100:8000` again
2. It **won’t work** – because that’s a **private IP** not accessible from outside your network

---

## Quick Comparison Table

| Feature                        | Private IP          | Public IP              |
| ------------------------------ | ------------------- | ---------------------- |
| **Used in**              | Local network only  | Internet-wide          |
| **Assigned by**          | Your router         | Your ISP               |
| **Example**              | `192.168.1.15`    | `203.0.113.45`       |
| **Visible on internet?** | No                  | Yes                    |
| **Purpose**              | Local communication | External communication |

---

## Use Cases

**Private IPs are useful for:**

* File sharing between home devices
* Local development and testing
* Smart home device connections

**Public IPs are required for:**

* Hosting websites
* Remote access to your home or office
* Running internet-facing services

---

## How to Make Local Services Public

Want to expose your local server to the internet?

You’ll need:

1. **Port forwarding** on your router (maps traffic from public IP to your local device)
2. **Dynamic DNS (DDNS)** if your public IP changes often
3. **Security precautions** like firewalls, authentication, etc.

---

## Final Takeaway

Your **router** connects your **private devices** (laptop, phone, etc.) to the **public internet** using  **NAT** .

* **Private IPs** stay inside your network
* **Public IPs** let you talk to the outside world

---
