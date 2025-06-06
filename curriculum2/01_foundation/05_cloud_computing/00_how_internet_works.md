
# What Happens When You Enter a Web URL in the Address Bar?

Ever wondered what *actually* happens after you type something like `https://www.example.com` into your browser and hit Enter?

Even though the website loads in a few seconds, there’s a lot going on in the background. Let’s break it down step-by-step — even if you're  **not from a technical background** .


![1749186353993](image/00_how_internet_works/1749186353993.png)

---

## First: What is a Cache?

Before we dive in, let’s clear up a few important terms — starting with  **cache** .

### In Simple Terms

A **cache** is like a short-term memory your computer uses to **remember things it's seen recently** — so it doesn’t need to ask again.

---

### Real-Life Analogy

> Imagine visiting your favorite café. After a few visits, the staff remembers your usual order — so they serve you faster. That’s what a **cache** does for websites!

---

### Why Cache Matters

* Speeds up website loading
* Reduces internet usage
* Lightens the server’s workload

Caches exist in:

* Your browser
* Your computer’s operating system
* Your Wi-Fi router
* Even at your Internet Service Provider (ISP)

---

## Next: What is DNS?

Now let’s talk about **DNS** (Domain Name System) — one of the most important pieces of how the web works.

### In Simple Terms

 **DNS is like the internet’s phonebook** . You type a website’s name (like `www.google.com`), but computers need an **IP address** (like `142.250.182.36`) to connect.

DNS finds the correct number (IP) for the name (domain).

---

### Real-Life Analogy

> You save your friend’s name as “Mom” in your contacts. But your phone dials her number, not her name. That’s what DNS does.

---

## Finally :What is TCP?`

We also need to understand  **TCP (Transmission Control Protocol)** .

### In Simple Terms

TCP is the rule system that makes sure data **gets from one place to another safely and in order** — kind of like a careful postal service.

---

### Real-Life Analogy

> If you send a long letter in multiple envelopes, TCP:
>
> * Numbers each envelope
> * Ensures all arrive
> * Reassembles them in the right order

---

## Now Let’s Walk Through What Happens When You Enter a Web URL

---

## 1. Understanding the URL

A **URL (Uniform Resource Locator)** is just a fancy term for a website's address — like the street address of a shop, but on the internet.

For example:

bash

https://www.example.com/page?id=123

Your browser splits this into:

| Part                | Meaning                                                                   |
| ------------------- | ------------------------------------------------------------------------- |
| `https`           | **Protocol**— how to communicate (securely, in this case)          |
| `www.example.com` | **Domain name**— human-readable address of the site                |
| `/page`           | **Path**— specific location/resource on the website                |
| `?id=123`         | **Query string**— extra data to pass to the website (like filters) |

---

## 2. DNS Lookup: Finding the Server’s IP Address

The browser now needs to find out: **Where is `www.example.com` hosted?**

It checks in this order:

1. **Browser cache** — Has it visited recently?
2. **Operating System cache** — Is it saved on your computer?
3. **Router cache** — Has your home Wi-Fi seen it before?
4. **ISP cache** — Your internet provider might have it stored.

If none of those know, the browser asks a **DNS provider** (like Google DNS `8.8.8.8`, Cloudflare `1.1.1.1`, or your ISP’s DNS).

Result: It gets the IP address, like `93.184.216.34`.

---

## 3. Making the Connection: TCP & HTTPS

Now that the IP address is known, the browser connects to the server using  **TCP** .

### TCP Handshake:

It’s like a polite greeting:

1. Client ➝ Server: "Hello, can we talk?" (SYN)
2. Server ➝ Client: "Yes, let’s talk!" (SYN-ACK)
3. Client ➝ Server: "Great, I’m ready!" (ACK)

This 3-step process ensures both sides are ready and in sync.

### Secure Connection (HTTPS):

If the URL uses `https://`, an extra step happens — a **TLS handshake** — to **encrypt** all communication (keep it private and safe).

---

## 4. Sending the Request: HTTP

The browser now sends a **request** for the actual content, like:

> "Please give me the page `/page?id=123`."

This request includes:

* The **URL path**
* Info about your browser (User-Agent)
* Any **cookies** (e.g., if you're logged in)

---

## 5. Optional: Load Balancer

Big websites often use a **load balancer** to spread traffic across multiple servers. It decides:

* Which server is least busy
* Which one is closest
* Which one is healthiest

---

## 6. Server Routing and Application Logic

The chosen server:

1. Checks if the page is already **cached** (for speed).
2. If not cached, passes the request to its internal code (called a  **router** ) to decide what to do.
3. May execute logic in a **controller** to generate the correct content.

---

## 7. Backend Services and Databases

If the page is dynamic (like a news feed or user dashboard):

* The server asks a **database** or another **backend service** for data.
* It then combines this data into a response.

---

## 8. Server Sends an HTTP Response

The server prepares a package:

* A **status code** (`200 OK`, `404 Not Found`, etc.)
* The **content** (like an HTML page or image)
* **Headers** with instructions for the browser

---

## 9. Data Travels Back to Your Browser

The response is sent back over the same TCP connection.

Since data may be large, it’s broken into **packets** and sent piece-by-piece.

The browser reassembles everything.

---

## 10. Browser Receives the Response

Now the browser:

* Reads the **status code** (Did it work?)
* Follows any **instructions** in the headers
* Starts processing the **HTML** content

---

## 11. DOM Construction: Building the Web Page

As the browser reads HTML, it builds the **DOM** — a tree-like structure representing:

* All text and elements
* Where things should appear
* What they do (like buttons or links)

---

## 12. Fetching Extra Resources

While reading the HTML, the browser finds more things to download:

* CSS files for styling
* JavaScript files for interactivity
* Images, fonts, icons, videos

It sends **additional HTTP requests** for all of these.

---

## 13. Final Rendering

Once all resources are in:

* CSS styles are applied
* JavaScript is executed
* The browser paints the page on the screen (a process called  **rendering** )

---

## 14. The Page Is Live!

You can now:

* Scroll
* Click buttons
* Fill forms
* Watch videos
* Read content

Some interactions might send **new requests** (AJAX or form submissions), starting parts of this process again.
