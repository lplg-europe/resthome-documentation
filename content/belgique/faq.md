---
modules: []
sectors: [mr, csj, rs]
---

# FAQ — Belgium

:::{rh-description}
Short answers to frequently asked questions on what is Belgian in WideCare: eID, Katz, NISS, MDA insurability, eAgreement, eFact, the INAMI allowance, occupancy, annexes and absences seen by the mutuality.
:::

:::{rh-faq}
How do I check a resident's insurability (MDA)?
: On the resident's record, click Verify Insurability, or create an MDA request (eHealth → Insurability → MDA Requests) and click Send (Sync): the response comes back immediately. For a whole month, run a batch at the start of the month, then Check MDA on the generated period for anyone left, before generating the eFact.

How do I generate an eFact period?
: Open the month's period in Draft state, click Generate, leave Residents empty for all active residents (or pre-fill them with Load MDA Success / Load MDA Pending), then click Generate. The period moves to Generated: the Katz allowance, the INAMI share and the resident share are computed for each resident.

How do I send an eFact period and follow the responses?
: From the eFact Cockpit or the batches, click Send all: the batches go to the mutualities through eHealth. Then click Fetch responses; each batch moves from Sent (platform) to Acknowledged (OA), then Settled — or Partial Reject / Rejected — with WideCare reconciling the amounts automatically.

Why is an eFact invoice rejected, and how do I fix it?
: The rejection code and reason state the cause (insurability, allowance, dates). Fix it: the refused services go on the waiting list (Services on hold) and leave in the next sending to that insurer; a fully rejected file is retransmitted under the same sending number.

What is an eFact batch per union?
: Sendings are grouped by union of mutualities (100 National Alliance, 300 Solidaris, 500 National Union, 600 CAAMI, 900 HR Rail…), not per small individual mutuality. WideCare takes care of the grouping.

How do I score a resident's Katz?
: From the resident file, open Katz, click New and score the criteria from 1 to 4 (the six daily activities and the orientation in time and space), then Confirm, Sign and Validate. The category is computed from the scores; the allowance follows at the next generation of the period.

What are the Katz categories?
: O (independent), A (light dependency), B (moderate dependency), C (heavy dependency), Cd (dependency with dementia), D (dementia diagnosed by a specialist) and Ccoma (comatose). Under the AViQ rates, the dependency allowance is the same amount for every category; the category serves to declare the right profile to the mutuality.

How do I invoice a month from A to Z in Belgium?
: Open the period and click Generate, then Check MDA, then Generate eFact, then Create Invoices and confirm the resident share; send the eFact batches to the insurance organisations, get the responses, then close the period. The resident share and the mutuality share progress in parallel on the same period.
:::

This page gathers the short answers to the questions that only arise in
**Belgium**: the Katz scale, the NISS, the exchanges with the mutualities over
eHealth and the INAMI allowance. Each answer links to the page that details it.
The questions valid in every country are in the [FAQ](../faq.md).

---

## Getting started in Belgium

### What does the dashboard show in Belgium?

The **Billing → Dashboard** gains two Belgian cards. **Rest home** counts what
to prepare before billing: **MDA to request**, **Katz to assess**, **Agreement
requests to send** and **Admission not agreed by the OA**. **Insurer billing
(eFact)** shows the eFact stacks: **To send**, **Awaiting OA**, **To correct**,
**To reconcile**, **OA payments overdue**… Click a figure to open the records
behind it.
→ [Billing a month in Belgium](facturation.md)

### Where do I configure the Belgian rooms and rates?

In the **Nursing Home** app, menu **Configuration → Rooms**: give each room its type (**MR**,
**MRS**, single, double…). In the **Billing** app, menu **Configuration**: define the
**INAMI rates** (allowance per Katz category) next to the accommodation rates, under **Rates and
Rules**, and create the **mutualities** under **Payers**.
→ [Configuration](../configuration/index.md) ·
[The INAMI dependency allowance](forfait-inami.md)

---

## Residents & Katz

### What must I enter on a resident's file in Belgium?

The **NISS** if known, and the **mutuality**. Without a NISS, the eAgreement
agreements cannot be sent; the MDA check can still be made with the membership number
(**Insurance Member Code**). You can create the resident and complete the NISS later.
→ [Admitting a resident in Belgium](admission.md)

### Which stay types exist in Belgium?

A stay is **MR**, **MRS** or **day care (CSJ)**: the stay agreement carries the
type, and it drives the INAMI rates and the annexes sent to the mutuality.
→ [Admitting a resident in Belgium](admission.md)

### What does starting a stay trigger in Belgium?

On top of what it does in every country, starting the stay creates the
**admission eAgreement** (Annexe 7), if the NISS is present.
→ [Admitting a resident in Belgium](admission.md)

### How do I score a resident's Katz?

From the resident file, open **Katz**, click **New** and score the criteria —
the six daily activities (washing, dressing, transferring, toileting,
continence, eating) and the orientation in time and space — from **1**
(independent) to **4** (totally dependent). Then **Confirm**, **Sign** and
**Validate** (validation is reserved to the head nurse or the physician).
WideCare computes the category in line with the regulation; the allowance
follows at the next generation of the period.
→ [The Katz assessment](katz.md)

### What are the Katz categories?

**O** (independent), **A** (light dependency), **B** (moderate dependency),
**C** (heavy dependency), **Cd** (dependency with dementia), **D** (dementia
diagnosed by a specialist) and **Ccoma** (comatose). Under the AViQ rates, the **allowance amount is the same for
every category**, including O; the category serves to declare the right profile
to the mutuality.
→ [The Katz assessment](katz.md)

### What happens as long as there is no validated Katz?

As long as no **validated** Katz exists, the resident has **no category** and
**no allowance**: when the period is generated, their accommodation is billed
but their row shows **No Katz**, and the period's thread names them. The
billing dashboard counts them under **Katz to assess**. Validate the Katz (the
months still open update on their own when **Automatic billing refresh** is
on), and send it through an eAgreement Light request to declare the right
category to the mutuality. → [The Katz assessment](katz.md)

### How do I record a Katz worsening?

If the resident's condition deteriorates, enter a **new evaluation** with a
**worsening reason**. WideCare then prepares the update of the care agreement
(**Annexe 10**): the reason is carried over automatically, and the clinician's
signature completes the document.
→ [The Katz assessment](katz.md)

### How do I transfer a resident MR ↔ MRS?

On the **stay**, use **Internal Transfer**, give the new type and the date/time,
then **Confirm transfer**. WideCare splits the billing on the right date, at the
matching rate; this is not a new admission and the INAMI intervention (the
allowance) stays continuous.
→ [Internal transfer (MR ↔ MRS)](ehealth/eagreement-transfert.md)

### How do I read a resident's eID card?

Plug the reader into a Windows computer, install the eID reader once from the
link WideCare offers, then click **Read eID Card** on the admission request or on
the person's record in the **Contacts** app. The identity, the NISS and the card's details
fill in on their own.
→ [Reading the eID card](lecture-eid.md)

### Can WideCare tell me a candidate on the waiting list has died?

Yes. Filter the admission requests on **Waiting list** and run **Check
insurability (MDA)**: a death the mutuality reports closes the request with the
reason **Died before admission**. The **Waiting list check** setting runs it
every month.
→ [Admitting a resident in Belgium](admission.md)

---

## Insurability (MDA)

### What is the MDA and what is it for?

The **MDA** checks that a resident's **insurability is in order** and identifies
their **exact mutuality** by querying **MyCareNet / WalCareNet** for you over a
given period. It is the essential prerequisite for the eFact sending.
→ [Insurability (MDA)](ehealth/mda.md)

### How do I check a resident's MDA insurability?

Create an **MDA request** (menu **eHealth → Insurability → MDA Requests**) with
the resident, the pre-filled NISS and the period (current month by default),
then click **Send (Sync)**: the sending is immediate and the response comes back
at once. Then read the summary and the insurability periods.
→ [Insurability (MDA)](ehealth/mda.md)

### How do I check several residents at once?

Launch the check **in batch**: select the residents (you can **paste a column**
of names/NISS), the period, then send the whole batch. Use **Send Sync** for
small volumes, or **Send Async** for large monthly batches — the response is
then retrieved with **Check Responses** (requires at
least 2 residents).
→ [Insurability (MDA)](ehealth/mda.md)

### When should the MDA be done?

Do a batch MDA **at the start of the month** (**eHealth → Insurability → MDA
Batches**): the generation wizard loads its results. Then, on the generated
period, **Check MDA** covers the residents still without a request — always
**before** generating the eFact. This avoids later eFact rejections due to a
wrong mutuality or a loss of insurability.
→ [Insurability (MDA)](ehealth/mda.md)

### What does "insured but not in order" mean?

If the beneficiary codes come back as zero (insured but unpaid contributions /
problematic file), WideCare shows an **alert**: the resident is affiliated but
**not in order**. This must be clarified with them or their mutuality before
invoicing the OA.
→ [Insurability (MDA)](ehealth/mda.md)

### What does WideCare update after a successful MDA?

The resident file is corrected automatically: the **mutuality (OA)** if it
differs from the profile, the **BIM status**, the **affiliation number**, the
**identity** if fields were missing, and the **date of death** if the OA reports
it. For residents under a special scheme (INIG, CEE, Fedasil, foreign,
private…), WideCare **does not overwrite** the profile's mutuality.
→ [Insurability (MDA)](ehealth/mda.md)

### What to do in case of an MDA error or no response?

A request the platform closed without any answer shows **No Facet
(closed-out)**: on the batch, use **Retry No-Facet**; if it persists, **Contact
CIN** from the request's thread. For a rejection by the OA, use **Contact OA**
(the reason is shown); for a technical error, **Contact CIN**.
→ [MDA errors — causes and solutions](ehealth/mda-erreurs.md)

### What happens when a resident loses, then regains, insurability?

WideCare compares with the previous check and shows the result in the
**eHealth** tab of the billing period. A resident who is **no longer insurable**
is listed there; on the eFact batch, **Put non-insured on the waiting list** moves
their services to the eFact waiting list. Once the resident is **insurable
again**, the next **Generate eFact** releases those services and they leave with
the next sending to the OA. There is no separate action to run.
→ [Insurability (MDA)](ehealth/mda.md)

---

## Agreements (eAgreement)

### What is the eAgreement?

When a resident is admitted, is absent, returns or leaves the institution, the
mutuality must be informed electronically. WideCare **automatically prepares**
the eHealth notification matching your action; most of the time, you have
nothing extra to enter — just to check and, if needed, to send.
→ [Agreements (eAgreement)](ehealth/eagreement.md)

### What is the difference between eAgreement and eAgreement Light?

The **eAgreement** is the care coverage agreement (linked to the Katz category
and the allowance). The **eAgreement Light** groups the simpler notifications
tied to the resident's **movements** (admission, absence, departure, return) —
these are the ones WideCare generates on its own as you go.
→ [Agreements (eAgreement)](ehealth/eagreement.md)

### Which document is prepared depending on the action?

Start a stay → **Admission agreement (Annexe 7)**; record an absence /
hospitalisation → **exit notification (Annexe 11)**; resident return →
**readmission (Annexe 7)**; validated Katz worsening → **update of the care
agreement (Annexe 10)**; end of stay / death → **exit notification (Annexe 11)**.
→ [Agreements (eAgreement)](ehealth/eagreement.md)

### What are the statuses of an agreement, and what to do if rejected?

An agreement goes through **Draft** (prepared, not sent), **Sent (platform)**,
**Awaiting the OA**, then **Accepted** or **Refused** — the decision recorded
from the mutuality's letter, or read electronically with **eAgreement Light
v2**. **Rejected** is an electronic reject, with a
reason, to correct and resend. If rejected, WideCare shows the **reason in
plain language, in French and in Dutch**, directly on the agreement — so you know
what to fix (often NISS, mutuality or dates) before resending.
→ [Refused agreement (eAgreement) — causes and solutions](ehealth/eagreement-refus.md)

### Can a movement be recorded without a NISS?

Without a NISS, the agreement cannot be transmitted. You can still record the
movement (admission, absence…): WideCare notes it and invites you to complete
the NISS as soon as possible.
→ [Agreements (eAgreement)](ehealth/eagreement.md)

---

## Electronic invoicing (eFact)

### What is the eFact?

The **eFact** is the **electronic** sending of the **mutuality share** (the
INAMI allowance) to the **insurance organisations (OA)** through the eHealth /
MyCareNet network. WideCare builds the files, transmits them and **follows the
responses** — acknowledgements of receipt, settlements, acceptances and
rejections.
→ [Electronic invoicing (eFact)](ehealth/efact.md)

### How do I generate an eFact period?

Open the month's period in **Draft** state and click **Generate**; in the
wizard, leave **Residents** empty for all active residents (or pre-fill them
with **Load MDA Success** / **Load MDA Pending**), then click **Generate**. The period moves to **Generated**: WideCare has
computed, for each resident, the Katz allowance, the INAMI share and the
resident share.
→ [Electronic invoicing (eFact)](ehealth/efact.md)

### How do I check a period before invoicing in Belgium?

Among the counters at the top of the period, **MDA** and **Katz à faire** are
Belgian: handle them with the others. Then run **Check MDA** to verify
insurability, and **Generate eFact** — both come before **Create Invoices**.
→ [Billing a month in Belgium](facturation.md)

### How do I generate the eFact batches?

Once the period is **Generated** and the MDA requested, click **Generate eFact**
— before **Create Invoices**; the batches are built from the period's
mutuality lines, not from the invoices. WideCare builds the **batches** — one electronic file per insurance organisation
— then shows the **eFact Batches** list (OA, reference, month, status,
invoiced/accepted/refused amounts, and code + reason in case of refusal).
→ [Electronic invoicing (eFact)](ehealth/efact.md)

### What is a batch per union?

Sendings are grouped **per union** (the big OA families), not per small
individual mutuality: **100** (National Alliance), **300** (Solidaris), **500**
(National Union), **600** (CAAMI), **900** (HR Rail)… WideCare takes care of the
grouping.
→ [Electronic invoicing (eFact)](ehealth/efact.md)

### How do I send an eFact period and follow the responses?

Open **eHealth → eFact → To Handle → Cockpit** (or the batches) and click **Send all** (or
batch by batch); the sendings go to the mutualities through eHealth. Then click
**Fetch responses**: each batch moves from **Sent (platform)** to
**Acknowledged (OA)**, then **Settled** — or **Partial Reject** / **Rejected** —
with WideCare automatically reconciling the accepted/refused
amounts.
→ [Billing a month in Belgium](facturation.md) ·
[Electronic invoicing (eFact)](ehealth/efact.md)

### I receive an acknowledgement of receipt (931000) after sending, should I wait?

**Yes.** The **931000** only confirms that the insurance organisation
**received** the batch and passed the first check — it is not the final result.
There is **nothing to resend**: wait for the **settlement (920900)**, which
states what is accepted and paid (a few days). In the meantime, a **920098**
(warnings, accepted anyway) or a **920099** (global rejection, to fix and
resend) may arrive.
→ [Electronic invoicing (eFact)](ehealth/efact.md) ·
[eFact rejections — causes and solutions](ehealth/efact-rejets.md)

### Why is an eFact invoice rejected, and how do I fix it?

If a batch (or part of it) is **rejected**, the rejection **code** and
**reason** tell you why (insurability, allowance, dates…). Fix the cause, then
send again: the refused services go on the waiting list (**Services on
hold**) and leave in the **next sending** to that insurer, since an insurer
accepts one sending per month. A file rejected as a whole is **retransmitted**
under the same sending number.
→ [eFact rejections — causes and solutions](ehealth/efact-rejets.md) ·
[Services on hold](ehealth/efact-attente.md)

### Is there still a deadline to send the eFact?

**No.** The former sending deadline — the 20th of the following month — was
**abolished**: a late batch is no longer refused, and the period card no longer
counts down. What still runs is the insurer's **payment** deadline (end of the
2nd month after the sending), which opens the right to late-payment interest:
send as soon as the month is billed.
→ [Payment tracking and settlement reconciliation](ehealth/efact-paiements.md)

### A sending got no certain answer: should I resend it?

**No, not blindly.** When the answer to a sending is lost (time-out,
interruption), WideCare never resends it on its own: it lists it in **eHealth →
Configuration → Monitoring → Sends to check**, where you say whether MyCareNet received it.
→ [eHealth](ehealth/index.md)

---

## Billing in Belgium

### How do I invoice a month from A to Z in Belgium?

Open the period (**Billing → Facturation → Periods → Billing Periods**), click
**Generate**, then **Check MDA**, then **Generate eFact**, then **Create
Invoices** and **Confirm** the resident share. Send the eFact batches to the
OAs, get the responses, and finally **Close Period**. The highlighted button of
the period always shows the next step. WideCare runs in parallel the resident share (classic invoices) and
the mutuality share (eFact) on the same period.
→ [Billing a month in Belgium](facturation.md)

### Where do I see the occupied beds against my approvals?

In **Billing → Facturation → Periods → Occupancy MR / CS / MRS**: one column per sector,
one row per Katz category, the approved and free beds, and the occupancy of the
quarter. A banner flags the MR residents whose category would allow a transfer
to an MRS bed.
→ [Occupancy MR / CS / MRS](occupation-mr-mrs.md)

### Is the INAMI allowance split between the debtors?

No. Split billing only divides the resident share; the INAMI allowance goes to
the mutuality through the eFact.
→ [Split billing](../facturation-partagee/index.md)

---

## Absences & hospitalisations

### What is the effect of an absence on the INAMI allowance?

The **INAMI allowance** is computed on the **presence days**; an absence
**reduces** this allowance for the days concerned. On the day of departure and
the day of return, the **time** (Brussels time) decides: leaving at **12:00** or
later, or coming back before **12:00** — before **14:00** from a hospitalisation
— still counts as a present day, hence the importance of the departure and
return dates and times.
→ [Billing a month in Belgium](facturation.md)

### Which absences must be reported to the mutuality?

An absence of **more than 72 h**, or **any hospitalisation**: an **Annexe 11**
(exit notification) on departure, and an **Annexe 7** (readmission) on the
**return**. WideCare prepares them for **every** absence, when you confirm it
and when you record the return: check them, and send those the rule requires.
→ [Absences and hospitalisations](../facturation/absences.md) ·
[Agreements (eAgreement)](ehealth/eagreement.md)

---

## Departure & death

### What is sent to the mutuality on a departure or a death?

Closing the stay prepares the **exit notification (Annexe 11)** for the
mutuality. The INAMI allowance is invoiced in the month it is provided, so the
credit note only concerns the accommodation invoiced in advance.
→ [Departure and death](../facturation/depart-deces.md) ·
[Agreements (eAgreement)](ehealth/eagreement.md)

---

## What's next

- [FAQ](../faq.md) — the questions valid in every country.
- [Glossary — Belgium](glossaire.md)
- [The billing journey](parcours-facturation.md)
