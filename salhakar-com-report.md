# Salhakar AI (salhakar.com): Detailed Report

> Compiled 8 Dec 2026 from the live site (home, Kiki, Mira, Arjun, Pricing, About, Individual and Enterprise pages). All claims below are what the site itself states. Figures and accuracy claims are marketing copy and were **not independently verified**.

---

## 1. What it is

**Salhakar AI** is an **AI-first legal platform for the Indian legal ecosystem**. Its tagline is *"Where Lawyers and AI Agents Draft Together"*, built around three values: **Accuracy, Authenticity, Accessibility**.

It bundles three specialised AI agents plus a large legal database into one workspace:

| Agent | Role | One-line summary |
|---|---|---|
| **Kiki** | Legal research | Searches Indian law, finds and compares judgments, gives cited answers |
| **Mira** | Legal drafting & review | Drafts, redlines and reviews legal documents on a Word-style canvas |
| **Arjun** | Courtroom simulator | Voice-based mock hearing with AI opposing counsel and AI judge |

Site workflow: **Kiki reads the case → Mira drafts the case → Arjun argues back → you're ready for court.** Inputs it expects: FIR, evidence, charge sheet and other case documents.

**Target users:** advocates, solo practitioners, junior lawyers, law students, researchers, moot court participants, educators, law firms, corporate legal teams.

## 2. Company

- **Operator:** ExpertSetu LLP (copyright line: © 2026 ExpertSetu LLP)
- **Founders:** Pratham Shah (CEO) and Parth Chelani (COO)
- **Status:** DPIIT-recognised, MSME-registered (per About page meta)
- **Mission:** make legal intelligence accessible through practical, source-backed AI tools
- **Vision:** an intelligent legal ecosystem accessible regardless of location or practice size
- **Platforms:** web app plus an Android app on Google Play (`salhakar.ai`). The site also mentions iOS, tablet and desktop support.
- **Social:** LinkedIn, WhatsApp channel, YouTube (@SalhakarAI), Instagram (salhakar.legal), X/Twitter (@SalhakarAI)
- **Careers page:** present (`/career`)

## 3. Kiki: Legal Research Agent

Described as a "go-to legal assistant accessible 24/7". Meta description: ask complex legal questions, get cited answers from 20M+ Indian court judgments, cross-reference statutes, draft documents, all in natural language.

### Features
- **Natural-language legal Q&A** with cited answers. Two modes shown in UI: **Normal** and **Deep** (autonomous deep research).
- **20M+ document search** across judgments, acts, precedents.
- **Upload & Query:** attach a contract, petition or notice and ask about key clauses.
- **Judgment summary:** open a judgment and click *AI Summary* for a structured brief (key issues, reasoning, ratio decidendi). Marketed as turning "100-page judgments into 2-minute briefs".
- **Judgment comparison:** select judgments in compare mode and read side by side (issues, reasoning, outcome); also export of comparison table to DOCX (shown in the Individual page demo).
- **Chat with Judgment:** ask Kiki about the judgment you're reading, beside the PDF.
- **Sources & Citations panel:** jump to the exact section in the Act.
- **Multilingual research and translation** (see §7).
- **BNS / BNSS / BSA cross-mapping** (see §6).
- Sample prompts on the page: *Find bail precedents under BNSS; Draft legal notice for cheque dishonour; Summarise this judgment in 5 points; Map IPC 420 to its BNS section; Compare two Supreme Court rulings; Translate this order to Hindi; What changed in BSA Section 63?*

### Corpus claims (Kiki page)
- Judgments, Bare Acts, Section mappings, Commission reports, Rules & Regulations, Notifications (exact counters are animated and not readable in the fetched text)
- "Updated daily"; real-time sync across the **Supreme Court, 25 High Courts and Central Gazettes**
- "Trusted by 12k+ users"
- "Continuously improving AI that learns from advocate feedback"

### Demo answer shown on site
A worked answer on anticipatory bail under **Section 482 BNSS, 2023** with statutory gate, conditions, discretionary tests and case law (Sibbia, Siddharam Mhetre, Sushila Aggarwal, Adri Dharan Das, Arnesh Kumar, Satender Kumar Antil). This is a showcase, not a live result.

### Disclaimer on site
*"Kiki AI can make mistakes. Please verify important legal information independently."*

## 4. Mira: Legal Drafting & Review Agent

"Mira drafts your sale deeds." Generate drafts from instructions, review existing ones, and work through corrections one at a time. **You approve every change.**

### Workflow: new draft
1. **Describe** the draft in plain language
2. **Answer** Mira's questions (parties, amounts, dates)
3. **Edit & format** on a Word-style canvas (fonts, alignment, structure)
4. **Download** as **PDF or DOCX**

### Workflow: existing draft
- Drop in a **DOCX**, or a **PDF** that Mira converts into an editable Word document
- **Review Draft:** audits the document under Indian law, flags risky clauses **by severity**, shows each fix as a red/green **redline**; accept, decline or accept all
- **Master Review:** scans the entire document for a court-ready final draft
- **Clause-level editing:** highlight any clause and ask Mira to rewrite, balance or tighten it, then replace the selection, insert at cursor, or propose as a **tracked redline**
- Mira has "full visibility" of the open document and can answer questions about it

### Document types listed
Sale Deed, Rent Agreement, Legal Notice, Power of Attorney, Affidavit, Gift Deed, Partnership Deed, Plaint, Written Statement, NDA, Lease Deed, Will, Bail Application, Mortgage Deed, Employment Contract, Bill Draft, Rules & Regulations, Vakalatnama, Writ Petition, MoU, Settlement Deed, Loan Agreement, Release Deed, Share Purchase Agreement, Summons Reply, Consent Terms.

### Sample drafts published on site
1. Legal Notice for Recovery of Commercial Dues (₹2,00,000), Indian Contract Act / Order XXXVII CPC
2. Special Civil Application under Article 226 (Trade Licence Renewal), Gujarat High Court
3. Special Civil Application under Article 226 (GPMC Act trade licence)
4. Regular Bail Application under Section 483 BNSS, 2023 (cheating, Section 318 BNS)

### Example prompts
Draft a writ petition; prepare a bail application; reply to a legal notice; review a legal agreement; draft court submissions; draft a criminal complaint; prepare a legal opinion.

## 5. Arjun: Courtroom Simulator

A voice-driven mock hearing where you argue aloud against an AI opponent in front of an AI judge.

### Setup options
- **Case mode:** *Generated case* (no case needed) or *Real case* (upload FIR, petition or notice as PDF/DOCX/image; Mira reads parties, sections and facts)
- **Case type**
- **Your role:** Prosecution Counsel, Defence Counsel (the workflow text also mentions Judge)
- **AI difficulty:** Easy / Medium / Hard

### The session
- Presented as a **3D courtroom scene** with three animated participants who speak and gesture
- **You** argue by voice (or text); press *Finish* when your turn is done; a speech-to-text transcript builds alongside
- **Arjun (opposing counsel)** answers with counter-arguments on the case and law
- **AI judge** interrupts with questions on legal basis, asserted facts, relevance of authorities
- **Scored report out of 10** at the end: what worked, what to fix (argument structure, responses to the bench, quality of legal research, responses to opposing arguments, tone and delivery); downloadable, with option to continue for another round

### Kiki inside Arjun
Kiki receives the session context, so you can ask follow-ups like *"Why did the bench side with Arjun on my Section 35 notice argument and how do I fix it?"* without re-explaining the case.

### Stated limits (from the site)
- Sessions are simulations; fictional scenarios are not real cases or judgments
- Does not predict judicial outcomes
- Not a replacement for an advocate or professional judgment
- Scores are practice feedback, not an assessment of competence
- Citations link to sources, but verify authorities before relying on them
- The courtroom preview and sample report on the page are illustrations, not live sessions

## 6. Law Mapping (old code → new code)

Search any section of **IPC, CrPC or the Indian Evidence Act** and get the counterpart in **BNS, BNSS or BSA**. Examples on site:

| Old | New |
|---|---|
| IPC 302 (Murder) | BNS 103 |
| CrPC 154 (FIR) | BNSS 173 |
| IEA 65B (Electronic records) | BSA 63 |
| IPC 420 (Cheating) | BNS 318 |

Kiki's marketing adds "line-to-line citations" linking mapped sections to paragraphs of Supreme Court and High Court judgments. A dedicated page exists at `/law-mapping`.

## 7. Multilingual & voice

- **Voice search** of legal data and **translation of legal documents**
- **15+ languages:** English, Hindi, Gujarati, Marathi, Bengali, Tamil, Telugu, Kannada, Malayalam, Punjabi, Odia, Assamese, Urdu, Nepali, Bhojpuri
- Claims to preserve legal terminology and context

## 8. Database & workspace

### Legal database (`/database`)
Browsable tabs including Supreme Court judgments ("Recent Judgment") and Central Acts ("Bare Acts"). Semantic search plus advanced filters (Individual page: "semantic search, not just keyword matches").

### Workspace
- Synchronised **chats, notes, bookmarks and hearing dates**
- **Bookmarks** and paragraph-level **margin notes** on judgments
- **Court calendar / diary:** hearings, filings, meetings; the demo shows cause-list sync
- **Recent activity, continue-chat, collaborations dashboard** (home preview)
- **Collaboration:** share Kiki chats, bookmarks, notes and drafts via secure links; shared items have **Editor / Viewer** roles
- **Revision scheduling:** reminders for revising captured research (aimed at students)
- **Credits meter** shown on dashboard (e.g. "84 / 100")

## 9. Privacy & security claims

- Data is **never used to train** Salhakar's models
- **No selling or sharing** of user information
- Documents and chats **private to your account**
- **End-to-end encrypted conversations** (as stated by the site)
- Minimal data collection; "we never ask for confidential insider information"

> Worth scrutiny if you handle client-privileged material: "end-to-end encrypted" is a strong claim for a service that must process your text server-side to run AI on it. Check the Privacy Policy (`/policy/privacy`) and Terms for specifics.

## 10. Plans & pricing (individual)

| | **Free** | **Basic** | **Pro** (Popular) |
|---|---|---|---|
| Price | ₹0 | ₹1,499 / month | ₹3,999 / month |
| AI credits | 250 (lifetime) | 1,500 / month | 4,000 / month |
| Workspaces | 2 (lifetime) | 10 / month (+2 carryover) | Unlimited |
| Document downloads | 2 | 20 / month | Unlimited |
| Devices | n/a | up to 2 | up to 3 |
| Extras | Legal library, smart search + filters, multilingual voice search, standard priority | Priority support | Priority during high traffic, early access to features, Pro community, priority support |

- Prices exclude **18% GST**
- Billing: Monthly, Semi-annual (save 10%), Yearly (save 17%)
- **Top-ups:** 1 credit = ₹1; credits never expire and work alongside a subscription
- Coupon codes and "wallet share codes" are supported
- A feature-wise credit usage guide exists on the pricing page
- Pricing is stated as subject to change

**Enterprise / law firms:** "Get Early Access" only; the page lists no specifics. Positioning is collaborative workspaces, enterprise data security and "sovereign legal intelligence" for firms and corporate legal teams. Contact is required.

## 11. Content & resources

Blog (`/blog`) with SEO-style articles, e.g.:
- *How AI Is Transforming Legal Research in India* (31 Aug 2026)
- *Is IPC Still Applicable in 2026? Old vs New Criminal Law* (30 Aug 2026)
- *Best AI Legal Research Tool in India: How to Choose in 2026* (29 Aug 2026)

Other pages: Support/Contact, Careers, Privacy, Terms, Cookie and Refund policies.

## 12. Headline stats claimed

| Claim | Where |
|---|---|
| 20M+ judgments | Home, Kiki |
| 11,000+ acts | Home meta description |
| Supreme Court, 25 High Courts and Central Gazettes, synced daily | Kiki |
| 12k+ trusted users | Kiki |
| 15+ languages | Home, Individual |
| Accuracy rate, time reduced (counters present, values animated) | Home, Individual |

The home page also shows **"No testimonials yet."**

## 13. Observations & caveats

**Strengths (as presented)**
- Covers the full litigation loop (research → draft → argument practice) in one product
- Explicit, timely handling of the **IPC/CrPC/IEA → BNS/BNSS/BSA** transition
- Indian-language voice search and translation
- Word-style drafting with human-approved redlines rather than silent edits
- A real free tier plus pay-as-you-go credits

**Things to verify before relying on it**
- Accuracy and database numbers are self-reported. Test with matters you already know the answer to.
- The demo outputs on the site (Kiki answer, Arjun report, "99.4% line match") are illustrations.
- The Enterprise tier appears to be early access with little public detail.
- Credit consumption per feature is documented separately; heavy use of Deep research or drafting could burn through the Free (250 lifetime) or Basic credits quickly.
- Like any legal AI, outputs need citation checking. The site itself says so.

## 14. Key URLs

| Page | URL |
|---|---|
| Home | https://salhakar.com |
| Kiki | https://salhakar.com/kiki-ai |
| Mira | https://salhakar.com/mira |
| Arjun | https://salhakar.com/arjun |
| Pricing | https://salhakar.com/pricing |
| Individuals | https://salhakar.com/individual |
| Enterprise | https://salhakar.com/Enterprise |
| Law mapping | https://salhakar.com/law-mapping |
| Database | https://salhakar.com/database |
| About | https://salhakar.com/aboutus |
| Blog | https://salhakar.com/blog |
| Support | https://salhakar.com/support |
| Android app | https://play.google.com/store/apps/details?id=salhakar.ai |
