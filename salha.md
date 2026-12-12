

# 01 What you need to do


- Review the Salhakar backend services, APIs and AI features, limited to the endpoints, features, accounts and environments explicitly authorised by Salhakar.

- Exercise relevant API endpoints, service workflows, AI features and security controls. Record each valid issue with clear, safe evidence and enough detail for an engineer to reproduce it.

- For every finding, explain the problem, likely cause, affected users and data, severity, recommended fix, and how the fix should be tested and released to production.

- Do not make changes to production or attempt to deploy fixes. Describe the implementation and release approach instead.


# 02 Areas to review


<table>
 <tr>
  <th>AREA</th>
  <td>WHAT TO ASSESS (WITHIN APPROVED SCOPE)</td>
 </tr>
 <tr>
  <th>Backend API &amp; reliability</th>
  <td>Endpoint behaviour, request and response contracts, input validation, error<br/>handling, idempotency, retries, timeouts and key service workflows.</td>
 </tr>
 <tr>
  <th>Login &amp; access control</th>
  <td>Authentication, password and reset flows, sessions, logout, role<br/>permissions and access to another user's resources.</td>
 </tr>
 <tr>
  <th>Authorisation &amp; data<br/>exposure</th>
  <td>Authorisation checks on every endpoint, rate limits, and sensitive data<br/>returned in responses, errors or logs that the caller should not see.</td>
 </tr>
 <tr>
  <th>Secrets &amp; configuration</th>
  <td>Accidental exposure of API keys, tokens, credentials, debug details or<br/>sensitive configuration.</td>
 </tr>
 <tr>
  <th>Data, storage &amp;<br/>infrastructure</th>
  <td>Data model and query design, migrations, caching, and externally<br/>observable misconfigurations or unintended public exposure. No direct<br/>infrastructure access unless separately authorised.</td>
 </tr>
</table>


Recruitment assessment | Authorised testing only | salhakar.com


Page 1 of 5




<table>
 <tr>
  <th>AREA</th>
  <td>WHAT TO ASSESS (WITHIN APPROVED SCOPE)</td>
 </tr>
</table>


AI / LLM features


BACKEND & AI ENGINEERING | CANDIDATE ASSESSMENT


Prompt injection and jailbreak resistance, unsafe tool or function calling
actions, retrieval (RAG) access controls, leakage of confidential context,
unreliable or unvalidated outputs, and weak boundaries between users.


<table>
 <tr>
  <th>Async jobs &amp; integrations</th>
  <td>Job idempotency, retries and dead letter handling, webhook signature<br/>verification, third party API integration safety, and cross tenant data access<br/>during asynchronous processing.</td>
 </tr>
 <tr>
  <th>Payments &amp; subscriptions</th>
  <td>Plan access, entitlement checks, subscription states and whether restricted<br/>features can be accessed improperly.</td>
 </tr>
 <tr>
  <th>Privacy &amp; availability</th>
  <td>Exposure of personal or legal information, excessive data collection and<br/>reliability issues. No denial-of-service testing.</td>
 </tr>
</table>


# 03 Mandatory testing and safety rules


- Test only the exact domain, subdomains, API environments, accounts, features and time window approved by Salhakar. These boundaries will be shared with you in writing before you begin.

- Use only the test accounts and test data supplied or approved for this assignment. Do not access, copy, download or disclose real customer or confidential data.

- Do not use any credentials, API keys, tokens or secrets you discover, and do not attempt to access systems with them. Report the exposure safely.

- Do not perform destructive actions, data modification or deletion, denial of service or high volume scanning, phishing, social engineering, or attacks on third party services.

- Do not access databases, SSH, cloud consoles, source repositories or internal systems unless Salhakar has explicitly granted separate written permission.

- Do not change production settings, records, code or configurations, and do not deploy patches. Stop and report immediately if you suspect real data exposure or service impact.


# 04 Required format for every finding


Create a separate entry for each issue. If no issue is found in an area, say so; do not invent findings.


<table>
 <tr>
  <th>FIELD</th>
  <td>WHAT TO INCLUDE</td>
 </tr>
 <tr>
  <th>Finding title &amp; location</th>
  <td>Short descriptive title; the page, feature, endpoint or workflow affected.</td>
 </tr>
 <tr>
  <th>Problem &amp; evidence</th>
  <td>What happened, expected versus actual result, safe reproduction steps, and<br/>screenshots or logs with sensitive data removed.</td>
 </tr>
 <tr>
  <th>Impact &amp; affected parties</th>
  <td>What an attacker or user could achieve; whose data, account, workflow or<br/>service may be affected.</td>
 </tr>
</table>


Recruitment assessment | Authorised testing only | salhakar.com


Page 2 of 5




## FIELD


Severity & rationale


Likely cause


Recommended fix


Production implementation


Urgency


BACKEND & AI ENGINEERING | CANDIDATE ASSESSMENT


# WHAT TO INCLUDE


Critical, High, Medium, Low or Informational, with a short explanation of
likelihood and impact.


Your reasoned root cause hypothesis. Clearly label assumptions; do not
present guesses as confirmed facts.


Specific corrective action, including relevant validation, authorisation or
configuration changes.


How an engineer should implement, test, release and verify the fix,
including rollback considerations where relevant.


Whether an immediate containment action or patch is needed, and why.


# 05 Severity guidance


LEVEL


Critical


High


Medium


GUIDANCE AND EXAMPLES


Severe compromise or broad exposure, such as confirmed unauthorised
access to confidential user or legal data, or a major account or system
compromise.


Significant security or business impact, such as a credible cross user access
flaw, an exposed live secret or privilege escalation.


Meaningful but limited exploitability or impact; a weakness requiring
specific conditions or affecting a narrower workflow.


Low


Limited impact, such as an endpoint with no sensitive data returning an
incorrect error code, or a minor validation defect.


Informational


Hardening suggestion, design observation or code quality concern with no
demonstrated security or reliability impact.


Severity depends on demonstrated impact and context. A broken endpoint that holds no sensitive
data is generally low impact; an exposed API key or access to another user's confidential legal
documents may be critical or high. Do not inflate severity.


# 06 AI, tools and reference disclosure


# DISCLOSURE ITEM


AI platforms used


Repositories, documentation
& tools


WHAT TO PROVIDE


Every AI platform used, with its name, URL, purpose and exactly how it
assisted (for example brainstorming, code explanation, drafting or
analysis).


Repositories, documentation, websites, scanners, testing tools and other
external references used, with URLs and purpose.


Recruitment assessment | Authorised testing only | salhakar.com


Page 3 of 5




<table>
 <tr>
  <th>DISCLOSURE ITEM</th>
  <th>WHAT TO PROVIDE</th>
 </tr>
 <tr>
  <td>Open source repositories</td>
  <td>For any open source repository, library or code used: its name, URL,<br/>licence, the specific component used, and how you adapted or integrated<br/>it.</td>
 </tr>
</table>


Salhakar data disclosure


<table>
 <tr>
  <th>Verification responsibility</th>
  <th>You are responsible for verifying every claim, test result and<br/>recommendation, and must be able to explain your work and answer<br/>follow up questions.</th>
 </tr>
 <tr>
  <td></td>
  <td></td>
 </tr>
</table>


Permitted use & consequences


BACKEND & AI ENGINEERING | CANDIDATE ASSESSMENT


Whether any Salhakar information, screenshots, code or data was
entered into an AI platform. Do not upload confidential information or
real user data.


Disclosed AI assistance is permitted unless Salhakar states otherwise.
Undisclosed copying, fabricated evidence, or AI generated or generic
material submitted as your own independent investigation may result in
disqualification.


# 07 Submission requirements


- Submit one final report in Word (.docx) or PDF format.

- Include an executive summary, findings in the required format, a severity and priority overview, and the AI, tools and references disclosure.

- Use clear headings, numbered findings and readable evidence, and redact credentials, tokens, personal information and confidential data.

- If you found no confirmed issues, submit a concise report describing the areas reviewed, tests performed, limitations and observations.


# 08 Evaluation


Every report is reviewed by the Salhakar engineering team in a fair and transparent manner. Consistent
with the objective of this assignment, we look at:


- Investigation: depth and relevance of the areas tested and the method used.

- Evidence: clear, safe and reproducible proof for every finding.

- Risk judgement: accurate, well reasoned severity, without inflation.

- Fix and release plan: specific, production ready remediation with testing and rollback.

- Communication and integrity: a well structured report, respect for scope and complete disclosure.


Recruitment assessment | Authorised testing only | salhakar.com


Page 4 of 5




BACKEND & AI ENGINEERING | CANDIDATE ASSESSMENT


# 09 Candidate declaration


I confirm that this report reflects work I performed within the scope authorised by Salhakar. The findings
and evidence are accurate to the best of my knowledge. I have disclosed all AI tools, external references and
testing tools used, and I have not knowingly accessed, copied, modified or disclosed unauthorised data or
systems. I understand that I may be asked to explain and demonstrate my work, and that fabricated
findings or undisclosed copying may lead to disqualification.


<table>
 <tr>
  <th>CANDIDATE NAME</th>
  <th>EMAIL</th>
  <th>MOBILE NUMBER</th>
 </tr>
 <tr>
  <td>COLLEGE</td>
  <td>SEMESTER</td>
  <td>DATE</td>
 </tr>
</table>


# SIGNATURE


Recruitment assessment | Authorised testing only | salhakar.com


Page 5 of 5


