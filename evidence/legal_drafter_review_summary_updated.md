# Legal Drafter Review Summary

## 1. Context

The document under review is a **Software Development and Services Agreement under Indian law** for a custom business management platform.

Commercial baseline stated in the draft:
- Contract price: INR 18,00,000, exclusive of GST.
- The Term Sheet, Proposal and Commercial Correspondence contain conflicting instructions.
- The agreement is intended to identify those conflicts rather than silently choose one side's position.
- The draft includes five schedules, including a reconciliation schedule and a legal verification schedule.

The user clarified that the earlier revision had not been applied when the previous version was reviewed. The agreement pasted in the latest message is therefore the version to assess going forward. It contains several of the substantive changes that were previously requested.

## 2. What the latest version has implemented

### A. Conflicting commercial terms

Clauses 2.2–2.5 and Schedule 4 identify seven unresolved matters:
1. Project duration: 12 weeks vs 16 weeks.
2. Upfront payment: 30% vs 50%.
3. Acceptance period: 10 Business Days vs 5 days.
4. Custom IP ownership: assignment to the Client after full payment vs Developer ownership with a perpetual licence.
5. Liability-cap carve-outs.
6. India-only data residency vs the Developer's proposed overseas cloud.
7. Convenience termination notice: 30 days vs 90 days.

The agreement says Schedule 4 must be completed and signed before execution. It also states that no position should be inferred for an unresolved item. This is a meaningful improvement over the earlier draft, which selected some positions despite claiming not to.

### B. Intellectual property

Clause 11.4 is substantially expanded and applies only if Schedule 4 selects assignment to the Client. It now expressly addresses:
- Worldwide territory and the full legal term of the rights.
- Assignment of present and specified future project works.
- Copyright Act, 1957, Sections 18 and 19.
- Further documents and acts needed to perfect title.
- Written assignments from contributing employees, consultants, subcontractors and Affiliates.
- Copies of those assignments on request.
- A trust mechanism for rights that cannot be assigned immediately.
- An indemnity for failure to obtain valid upstream assignments.

Clause 11.5 also gives the Client a perpetual, irrevocable, royalty-free and transferable licence to embedded Developer Background IP to the extent needed to use, operate, maintain and modify the Deliverables.

### C. Acceptance testing

Schedule 3 now provides a more objective acceptance process:
- A written test-case register linked to Specification requirements.
- Preconditions, input data, test steps, expected results and pass/fail criteria.
- A 95% overall pass threshold, with all Critical and High severity test cases required to pass.
- Four defect severity levels: Critical, High, Medium and Low.
- Remediation periods and retesting.
- Unlimited retest cycles for Critical and High defects.
- A defects register for unresolved Medium and Low defects after two retest cycles.
- Deemed acceptance, acceptance certificates and a latent-defect process.

This is a substantial improvement over the earlier generic acceptance schedule.

### D. Liability

Clauses 19.2 and 19.3 now expressly connect specified carve-outs with the exclusion of consequential loss. The listed categories include:
- Confidentiality breaches.
- IP infringement and the Developer's IP indemnity.
- Personal data breaches and data protection breaches.
- Gross negligence, wilful misconduct and fraud.
- Death or personal injury caused by negligence.
- Liability that cannot lawfully be limited.

For the first three categories, the draft expressly says specified losses such as lost profits, revenue and goodwill are recoverable as direct loss notwithstanding Clause 19.3.

### E. Data protection and security

Clause 15 is now an operative data processing addendum rather than merely a promise to sign one later. It addresses:
- Client as data fiduciary and Developer as data processor, subject to confirmation against actual data flows.
- Processing purposes, duration, data principal categories and data categories.
- Documented instructions and legal compliance.
- Security measures and personnel confidentiality.
- Assistance with data principal requests and compliance obligations.
- Personal data breach notification within 72 hours.
- Prior written approval for subprocessors and flow-down obligations.
- Cross-border transfers, return and deletion.
- Audit rights and the relationship with the liability clause.

Clause 16 also sets out baseline security controls, including least-privilege access, MFA for administrative access, encryption, secure development, logging, vulnerability remediation, backups and disaster recovery.

### F. Arbitration

Clauses 24.2–24.6 now distinguish the arbitration agreement, appointment procedure, seat and hearing venue. They refer to:
- Section 7 for the arbitration agreement.
- Section 11 for appointment of the arbitrator.
- Section 9 for interim measures.
- The seat as the basis for supervisory jurisdiction, with hearings potentially held elsewhere without changing the seat.

### G. Termination and handover

Clause 22.1 now addresses:
- Amounts accrued and work actually performed at termination.
- Delivery of work for which the corresponding milestone payment has been received.
- Delivery of unpaid work after the outstanding amount is paid.
- A limited interim licence for unpaid work, only to the extent needed to operate and maintain Deliverables already delivered.
- Transition assistance, with different cost treatment depending on the termination ground.

This is more developed than the earlier generic termination consequences clause.

### H. Drafting assumptions and legal verification

Schedule 5 separates negotiated commercial terms, drafting assumptions, statutory matters and transaction-specific checks. It flags items such as stamp duty, GST, TDS, data protection, sector-specific rules, foreign exchange, labour law, open-source licensing, insurance and arbitrability.

## 3. Remaining issues and inconsistencies

The latest version is materially improved, but it is **not ready for execution**. The following points should be resolved.

### 3.1 Schedule 4 remains incomplete

The seven agreed positions are still blank. Under Clauses 2.4 and 2.5, the Parties should not execute the agreement until every item is completed and signed.

The unresolved matters affect core obligations, including project duration, payment, acceptance, IP ownership, liability, data location and convenience termination.

### 3.2 Schedule 2 conflicts with Clause 6.2

Clause 6.2 says the payment percentages and amounts are left blank pending agreement in Schedule 4. However, Schedule 2 still contains a complete 30% / 40% / 30% split and says it reflects the Term Sheet.

This is an internal inconsistency. Schedule 2 should either be left blank until agreement or clearly labelled as a non-operative illustration, with no conflicting operative payment figures.

### 3.3 Payment trigger for the beta milestone

The 40% beta payment in Schedule 2 is triggered by **delivery** of the beta version, not successful beta acceptance. Clause 7.6 says beta review is separate and does not constitute final acceptance, but the agreement should still state clearly what level of functionality or evidence makes the beta milestone payable.

The Parties should decide whether payment is due on delivery, beta acceptance, or delivery subject to a defined review process.

### 3.4 Acceptance period remains unresolved

Clause 7.2 and Schedule 3 defer to the acceptance period to be recorded in Schedule 4. That is consistent with the reconciliation approach, but the blank must be completed before execution.

Also clarify whether the period is measured in calendar days or Business Days. The source descriptions currently refer to both “10 Business Days” and “5 days”.

### 3.5 Project schedule is not fully reconciled

Schedule 1 lists M1 at Week 2, M2 at Week 8 and M3 at Week 12, while Clause 5.1 leaves the overall duration blank and Schedule 4 records a 12-week vs 16-week conflict.

If 16 weeks is selected, the Parties should expressly revise the milestone targets. The current note says the targets are to be read accordingly but does not provide a complete revised milestone schedule.

Clause 5.4 also says time is not of the essence. If the delivery date is commercially critical, the Parties should consider whether this is acceptable and whether delay remedies or escalation steps are needed.

### 3.6 IP and termination mechanics still need a clear interaction

Clause 11.4 makes assignment effective only after receipt of the entire Contract Price. Clause 22.1 separately provides for delivery of paid-for work and a limited licence for some unpaid work.

The agreement should make clear what rights the Client receives in:
- Completed milestones that have been paid for.
- Partially completed work for which a proportionate amount has been paid.
- Work delivered before final payment.
- Work in progress following termination.
- Deliverables where Schedule 4 selects a licence rather than assignment.

The current wording does not fully explain how the termination handover regime interacts with the selected IP model. The bridging licence is also narrow and may not permit the Client or a replacement developer to continue development.

### 3.7 Liability wording is improved but still needs commercial confirmation

Clause 19.1 states a general cap based on the Contract Price actually paid or payable as at the date the claim arises. Clause 19.2 says carve-outs apply subject to confirmation in Schedule 4.

The Parties must ensure Schedule 4 Item 5 matches the exact categories in Clause 19.2. Schedule 4 currently describes the Developer's proposal as excluding IP infringement and confidentiality breaches, while Clause 19.2 lists additional categories.

The treatment of regulatory penalties, third-party claims, data breach costs and direct versus consequential loss should be reviewed carefully. Whether a particular penalty or loss can lawfully be recovered depends on the facts and applicable law; the clause should not assume that every regulatory penalty is recoverable as contractual damages.

### 3.8 Data residency provisions need a single coherent rule

Clause 13.1 prohibits storage or processing of the described data until Schedule 4 Item 6 is completed. Clauses 13.3–13.4 then contemplate overseas processing with prior written approval and migration to India if approval is not granted.

Once the commercial position is selected, Clause 13 and Clause 15.8 should be aligned so there is one clear rule covering:
- Customer information and confidential business data.
- Personal Data.
- Backups, logs, support access and disaster recovery.
- Cloud provider and subprocessor locations.
- Remote access from outside India.
- Transfers and onward transfers.

The draft should not treat data residency and cross-border transfer of Personal Data as necessarily identical legal questions.

### 3.9 Subcontracting and subprocessor approval are not fully aligned

Clause 10.3 permits subcontractors and Affiliates to perform Services, subject to general safeguards. Clause 15.7 requires prior written approval for subprocessors processing Personal Data.

Clarify that Clause 10.3 does not permit a subcontractor to process Personal Data without the approval required by Clause 15.7. Consider whether approval should also be required for subcontractors with access to Confidential Information, production systems or source code, even if they do not process Personal Data.

### 3.10 Scope of work remains generic

Schedule 1 describes a general business management platform but does not specify actual modules, workflows, user roles, integrations, performance requirements, supported devices/browsers, reporting, migration requirements or measurable non-functional requirements.

The acceptance test register is helpful, but it cannot fully replace a sufficiently detailed Specification. The Parties should attach or incorporate the approved requirements and design documentation and identify which document controls if they differ.

### 3.11 Other drafting points

- Clause 2.1 places the Agreement, including its Schedules, first and then separately lists Schedule 1. This is redundant and may create ambiguity. State a clean order of precedence.
- Clause 2.5 says the Parties should not execute with unresolved items, but also describes what happens if they nevertheless do. The safer course is to complete all items before signature rather than rely on the fallback.
- Clause 13.2 still has blanks for the cloud provider and data-centre locations.
- Clause 24.4 still has a blank arbitration seat.
- Clause 25.2 still has a blank court-jurisdiction location.
- Schedule 1 still has a blank number of training sessions.
- Clause 20 requires insurance but does not state minimum coverage amounts, policy limits or evidence requirements.
- Clause 15.5 permits additional assistance at the Developer's standard rates without a rate card or approval process.
- Clause 15.6 uses a 72-hour notice deadline. The Parties should ensure this gives the Client enough time to meet any applicable statutory or regulatory reporting deadlines.
- Clause 17.4 makes rectification the primary remedy for warranty breach. Confirm whether this is intended to limit other remedies, especially for repeated or unremedied defects.
- Clause 18.4 gives the Developer options to procure a licence, modify or replace infringing Deliverables. It should address what happens if none of these options provides materially equivalent functionality within a defined period.
- Clause 21.6 permits termination for a change of control to a competitor, but “competitor” is not defined.
- Clause 22.1(a) includes non-cancellable commitments. Consider requiring prior Client approval, supporting evidence and a duty to mitigate.
- Clause 22.1(d) gives free transition assistance for selected termination grounds and charges standard rates otherwise. The scope, hours and rate card should be defined.
- Clause 24.3's requirement that the arbitrator have 15 years' experience may narrow the pool of candidates. Confirm that the qualification is intentional and workable.
- Clause 25.2 should be checked against the chosen seat and the courts that legally have supervisory jurisdiction.
- Clause 27.5 permits assignment to an Affiliate on notice. Consider whether this is acceptable for either Party, particularly where the Affiliate's financial standing or capability differs.
- Clause 27.7's no-third-party-beneficiary wording should be checked against the intended protection of indemnified Affiliates, directors, officers and employees under Clause 18.

## 4. Text and formatting issue

The pasted text repeatedly renders the letter “b” as “h” (for example, “husiness”, “Deliverahles”, “liahility” and “arhitration”). This appears consistent with a PDF font-mapping, OCR or copy/paste issue rather than necessarily being an error in the underlying document.

Check the original rendered PDF or DOCX before treating these as spelling mistakes. If the source file itself contains the substitutions, correct them throughout before execution.

## 5. Overall assessment

The latest version is a substantial improvement over the earlier version reviewed. The previously requested changes are now visibly present in the text:
- More complete conditional IP assignment.
- A detailed acceptance-testing schedule.
- An operative data processing addendum.
- Better alignment between liability carve-outs and the consequential-loss exclusion.
- A clearer distinction between arbitration seat and hearing venue.
- More detailed termination handover and transition provisions.

The remaining concerns are mainly about internal consistency, unresolved commercial elections and transaction-specific detail. The agreement should **not be signed in its current form** because Schedule 4 and several material blanks remain incomplete, and some schedules still contradict the clauses that defer to them.

A practical next revision should focus on:
1. Completing Schedule 4 and making every corresponding clause and schedule consistent with the selected positions.
2. Correcting the Schedule 2 payment inconsistency and deciding the beta payment trigger.
3. Completing the milestone plan and detailed Statement of Work.
4. Aligning IP ownership, paid-for work, work in progress and termination handover.
5. Finalising cloud/data-location rules and subcontractor approvals.
6. Completing all blanks and checking the statutory position as at the actual execution date.

## 6. Scope of this review

This is a drafting and consistency review of the text supplied in the conversation. It is not a verification of every cited statute, current commencement notification, regulatory requirement or judicial authority, and it is not a substitute for transaction-specific advice from an Indian lawyer before signature.
