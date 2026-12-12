# Phase 1: Reconnaissance & Environment Setup

This document outlines the setup and execution steps for the initial discovery phase of the Salhakar assessment.

## 1. Local Tooling & Proxy Setup (Burp Suite)
Since you are on Linux, we will use **Burp Suite Community Edition** (the industry standard for web/API testing).

### Installation (Linux)
1. **Download:** Go to [PortSwigger's website](https://portswigger.net/burp/communitydownload) and download the Linux 64-bit installer.
2. **Run:** Open your terminal and run:
   ```bash
   chmod +x burpsuite_community_linux_v*.sh
   ./burpsuite_community_linux_v*.sh
   ```
3. **Launch:** Start Burp Suite and select "Temporary Project" -> "Use Burp defaults" -> "Start Burp".

### Browser Configuration (The Easiest Way)
Burp has a built-in browser that is pre-configured to work with the proxy:
1. In Burp, go to the **Proxy** tab -> **Intercept** sub-tab.
2. Click **Open Browser**.
3. In that browser, navigate to `https://salhakar.com`.

---

## 2. Reconnaissance Checklist
Once your proxy is running, perform the following actions in the Burp browser to populate your **Sitemap**:

### A. Surface Mapping
- [ ] Visit the Home page, About, Pricing, and Blog.
- [ ] **Login:** Sign in with your provided test account.
- [ ] **Kiki:** Start a chat, try "Deep Research" mode, and upload a sample legal document.
- [ ] **Mira:** Open the drafting canvas, try generating a simple "Rent Agreement", and upload a DOCX/PDF for review.
- [ ] **Arjun:** Start a mock hearing session (use "Generated Case" to save time), speak/type a few arguments, and end the session.
- [ ] **Profile/Workspace:** Visit your dashboard, check credit balance, and try creating a "Shared Workspace" link.

### B. Traffic Export (For My Analysis)
1. In Burp, go to the **Target** tab -> **Site map**.
2. Right-click on `https://salhakar.com` (or their API domain).
3. Select **Engagement tools** -> **Analyze target** (to see total endpoints).
4. **Important:** Select all relevant requests in the history, right-click, and choose **Save items** as XML (ensure "Base64-encode requests/responses" is checked) OR export the Sitemap.

---

## 3. High-Level Inventory (Manual Check)
While browsing, keep an eye out for:
- **API Base URL:** Is it `salhakar.com/api/...` or a separate subdomain like `api.salhakar.com`?
- **Authentication:** Are they using `Authorization: Bearer <JWT>` or session cookies?
- **Third-Party Integrations:** Do you see calls to `openai.com`, `anthropic.com`, `aws.amazon.com`, or STT (Speech-to-Text) providers?
- **WebSockets:** Does Arjun use WebSockets (`wss://`) for the live courtroom audio/text?

---

## 4. Subdomain Discovery (Passive)
Run this in your terminal while performing the manual recon:
```bash
subfinder -d salhakar.com -o subdomains.txt
```

---

## Next Steps
Once you have browsed the site and captured traffic:
1. **Share the API structure:** Tell me the main endpoints you see (e.g., `/api/v1/kiki/chat`, `/api/v1/mira/draft`).
2. **Identify Auth:** Confirm if it's JWT or Cookies.
3. **Select 3 Targets:** We will pick the 3 most promising endpoints for our first IDOR and Prompt Injection tests.
