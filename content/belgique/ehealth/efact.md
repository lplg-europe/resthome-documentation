---
modules: [l10n_health_be_efact, l10n_health_be_perdiem_ehealth, healthcare_accommodation_billing, l10n_health_be_perdiem_billing]
howto_auto: true
sectors: [mr, csj]
---

# Electronic invoicing (eFact)

:::{rh-description}
The complete eFact guide for nursing homes (MR/MRS) with WideCare: generate, check insurability, build and send the INAMI allowances to the mutualities, invoice the resident share, step by step.
:::

:::{rh-faq}
I receive an acknowledgement of receipt (931000) after the eFact sending, should I wait?
: Yes. The 931000 only confirms that the insurance organisation received the batch and passed the first check — it is not the final result. There is nothing to resend: wait for the settlement (920900), which states what is accepted and paid. This can take a few days.

Is there still a deadline to send an eFact batch?
: No. The former "20th of the following month" sending deadline was abolished: a late batch is no longer refused. The insurer's payment deadline, and the late-payment interest it opens, run from the day the batch is sent, so send as soon as the month is billed.

One eFact batch per mutuality or per union?
: One batch per union of mutualities (100 National Alliance, 300 Solidaris, 500 National Union, 600 CAAMI, 900 HR Rail…), not per small individual mutuality. WideCare does the grouping automatically.

How do I correct a rejected eFact batch?
: The rejection code and reason state the cause (insurability, allowance, dates). Fix it and resend; the Resends counter avoids duplicates. When only some services were refused, put them on the waiting list (**Put refused services on the waiting list**): corrected, they leave in the next envoi.

What is the difference between the acknowledgement (931000) and the settlement (920900)?
: The 931000 only confirms that the insurance organisation received your batch and passed the first check. The settlement (920900) is the final result: it states the amounts actually accepted and/or rejected. Until the settlement arrives, nothing is final — but there is nothing to resend.

What does a global rejection (920099) on an eFact batch mean?
: The whole batch was refused by the insurance organisation. The rejection code and reason give the cause (insurability, allowance, dates…). Fix it, then resend the batch; the Resends counter keeps track of retransmissions to avoid duplicates.

How do I send rejected eFact lines again?
: Put them on the eFact waiting list (**eHealth → eFact → To Handle → Services on hold**), correct them, then click **Ready for the next envoi**: the next ordinary envoi to that insurer claims them again, without redoing the whole period.

Can I send a second envoi in the same month?
: No. An insurer accepts one envoi per month from a nursing home. What cannot leave with this month's envoi — a held service, a refused one, a credit note — waits on the waiting list **Services on hold** and leaves with the next ordinary envoi.

Can I invoice a resident through eFact if their insurability (MDA) is not validated?
: No. Without valid insurability (MDA), the resident cannot be invoiced to the mutuality under third-party payment. Run Check MDA on the generated period before generating the eFact, and correct the resident's mutuality if needed.

Is electronic invoicing (eFact) mandatory?
: Yes. The electronic sending of the INAMI allowances is mandatory: production started in April 2026 and the final deadline to be compliant is 1 October 2026. The former sending deadline per period was abolished.

A resident leaves or dies during an already invoiced month, what happens to the eFact?
: Part of the allowance was over-invoiced. WideCare detects it and shows it in the period's **Corrections pending** banner. On the resident side it prepares the corrective document; on the mutuality side, **Prepare the due credit notes** puts the credit notes on the waiting list, and they leave with the next envoi.

Where do I see the status of an eFact sending and its settlement in WideCare?
: On each batch, the status (Draft, Ready, Sent (platform), Transmitted (OA), Acknowledged (OA), Settled, Partial Reject, Rejected…) and the invoiced / accepted / refused amounts are displayed. For an overview of all sendings of a month, open the eFact Cockpit from the period or a dashboard card: it shows at a glance what is transmitted, accepted, rejected or awaiting settlement.
:::

The **eFact** is the **electronic** sending of the **mutuality share** (the
INAMI allowance) to the **insurance organisations** (OA), through the eHealth /
MyCareNet network. WideCare builds the files, transmits them and **follows the
responses** for you — acknowledgements, settlements, acceptances and rejections.

This guide walks you through from start to finish: generate a period, check it
and the insurability, build the eFact, invoice the resident share, send the
eFact and handle the returns.

:::{admonition} 2026 obligation
:class: info
Electronic invoicing of the allowances is **mandatory**. Production started in
**April 2026**; the final deadline to be compliant is **1 October 2026**.
The former sending deadline per period (the 20th of the following month) was
**abolished**; what still runs is the insurer's **payment** deadline — see
[Payment tracking](efact-paiements.md).
:::

:::{admonition} One envoi per month per insurer
:class: note
An insurer accepts **one envoi per month** from a nursing home. There is no
separate remainder or credit-note batch any more: a service held back, refused
by the insurer or to credit waits on the eFact waiting list (**Services on
hold**) and leaves with the next ordinary envoi — see [Services on hold (eFact
waiting list)](efact-attente.md).
:::

## The cycle of a period, at a glance

Each billing month is a **period** that goes through four states, in order:

| State | What it means |
|------|---------------------|
| **Draft** | The period is created, nothing is computed yet. |
| **Generated** | Allowances and shares are computed, resident by resident. The period is checked, the MDA requested and the eFact built at this stage. |
| **Invoiced** | The resident invoices are created. The eFact batches are sent and followed up until the close. |
| **Closed** | The period is finished and locked. |

The guiding thread, in the order the period itself proposes: **Generate →
check → Check MDA → Generate eFact → Create Invoices → send → follow the
responses → Close Period**. At each stage the next step is the highlighted
button on the left of the period — and the **To do** column of the list.

## 1. The periods dashboard

**Billing → Dashboard** opens the billing board, with its **Rest home** and
**Insurer billing** cards. Click **Billing periods** at the top of the board:
each month is a card summarising the essentials.

On the 1st of each month, WideCare creates the previous month's period if it
does not exist yet and, as long as it has no eFact batch, gives the eHealth
managers a to-do **eFact: bill …** on it.

On each card:

- the **status** of the period (Invoiced, Generated…);
- **Invoices** (number of invoices) and **Total**;
- **Resident Part** (the share charged to the resident);
- once nothing is left to send or to correct, the **eFact** state: **eFact:
  sent** with the date of the last sending, or **eFact: nothing to send**;
- badges for what is left: **to send**, **awaiting** (the OA's answer), **to
  correct** (rejected, to resend) and **to reconcile** — each one opens the
  batches behind it;
- shortcuts: **View Invoices**, **eFact** (the batches), **eFact Cockpit**.

![Billing periods cards for September, October and November, with the insurability button, the to send and to correct badges and the eFact shortcut](../../assets/screenshots/efact/periodes-cartes-mois.webp)

## 2. Generate the period (Draft → Generated)

Open the month's period. In **Draft** state, one button matters: **Generate**.
The counters at the top (**Supplements**, **Unbilled**, **MDA**,
**Agreements**…) already show what the month holds.

![Billing period in Draft state, with the Generate button, the counters and the Draft, Generated, Invoiced, Closed states](../../assets/screenshots/efact/02-periode-draft.webp)

A **"Generate billing"** wizard opens.

![Generate billing wizard: residents to bill, the Load MDA Success and Load MDA Pending buttons and the MDA colour legend](../../assets/screenshots/efact/03-generer-wizard.webp)

- **Billing Period / dates**: reminder of the month concerned.
- **Residents**: leave **empty for all active residents** (or target one
  resident for a specific case).
- **Load MDA Success** / **Load MDA Pending**: pre-fill the residents whose
  insurability (MDA) is already verified or still in flight — for instance
  from a batch MDA run at the start of the month. Each resident's colour
  gives the state of their MDA for this period: green (success), blue
  (pending) or grey (no MDA yet — run **Check MDA**).

Click **Generate**. The period becomes **Generated**: WideCare computed, for
**each resident**, the Katz allowance, the **INAMI share** (mutuality) and the
**resident share**.

![Period in Generated state: Check MDA, Create Invoices, Reset to Draft and Generate eFact buttons, the counters, and the residents table with Katz category, INAMI share and resident share](../../assets/screenshots/efact/04-periode-generated.webp)

The buttons now read **Check MDA**, **Create Invoices**, **Reset to Draft**
(clears the lines and draft invoices to compute again) and **Generate eFact**.
Banners at the top count the **services held back** for a later sending.

In the **Residents** tab, you find line by line:

- the **invoice type**, the **room** and the **stay type** (MR / MRS);
- **Invoice To** (who receives the invoice) and the **mutuality code**;
- the **Katz category** (B, C, Cd, D…) or **No Katz**;
- the **presence days** and **absence days**, and the **MDA request** state;
- the **INAMI share**, the **resident share** and the **total amount**.

The other tabs: **Billing Lines** (the line details), **Invoices**, **eHealth**
(the exchanges) and **Info**.

## 3. Check the period and the insurability

This is the most important step. At the top of the period, **counters** give
the health state of the month: **Supplements**, **Invoices**, **Absences**,
**Unbilled**, **eFact Batches**, **MDA**, **Agreements** and **Katz à faire**
(residents whose Katz evaluation is missing or to renew). A counter with
nothing behind it is not shown, except **MDA** and **Agreements**. A resident without a validated Katz gets no allowance: their row shows
**No Katz**.

:::{admonition} WideCare's self-check
:class: tip
After generation, WideCare combs through the period and **flags anomalies** in
the discussion thread. Each message describes the problem
**and** the action to take. The most frequent cases:

- **Room freed but still invoiced** (over-invoicing) — a resident left their
  room during the month, but the accommodation is still being invoiced. →
  Issue a **credit note** or close the accommodation.
- **Over-declared OA allowance** — the end of INAMI intervention (or a death)
  precedes the end of the period, but the allowance was declared beyond. →
  Credit the over-declared days (see "Credit notes and regularisations"
  below).
- **Death — accommodation still invoiced** — the resident died but the room
  has not yet been freed ("Close the accommodation").
- **Ongoing absences** — unclosed absences influence the allowance.

Handle each point (**Done** button once settled) before invoicing.
:::

### The waiting-list banners

Blue banners at the top of the period show what moves between months through
the eFact waiting list. Each one has a **See them** link to the services
concerned:

- **N service(s) held back** — services of this month that will travel in a
  later envoi (awaiting an OA agreement, removed by hand, or refused and not
  corrected yet).
- **N service(s) from an earlier month** — services held back at the time,
  released since, which join this period's envoi.
- **N service(s) ready** — released services that **Generate eFact** claims in
  this month's envoi.
- **N service(s) of this month** … **claimed by the envoi of a later period** —
  this month's services that left later, with their own service dates.

![Billing period with its blue waiting-list banners, each with a See them link](../../assets/screenshots/efact/attente-bandeaux-periode.webp)

These banners are information, not tasks. The work is on the waiting list:
see [Services on hold (eFact waiting list)](efact-attente.md).

**Check MDA** — once the period is generated, the **Check MDA** button sends
one insurability request per resident of the period to the mutualities, as a
batch. It is the next step as long as a resident billed to a mutuality has no
request; the step moves on once every request is **sent**, without waiting for
the answers. **Retry Failed MDA** resends the requests that ended in an error.
A resident without valid coverage cannot be invoiced under third-party payment.

## 4. Generate the eFact (the batches)

Once the MDA is requested, click **Generate eFact**, then **Generate Batches**
in the window that opens. WideCare builds the **batches** from the period's
mutuality lines — not from the invoices, which do not exist yet — one
electronic file per insurance organisation, then shows the **eFact Batches**
list.

Generation is refused while a resident has no Katz assessment at all: the
message opens their Katz evaluations. It is incremental — a second run only
bundles the lines not yet in a batch, so **Generate eFact** stays available on
an **Invoiced** period. Each generation also picks up the services released
from the waiting list.

### Services at risk of refusal

When some services are billed under an admission the insurer has not confirmed
yet, generation stops on a **Services at risk of refusal** window before
building anything. Claiming them invites a **300448** reject, which counts
toward the 5 % error rate that sinks the whole envoi.

- Each service is listed with its dates, its amount, the risk and the status of
  its agreement request (the arrow opens the request). A request still in
  **draft** was never sent: waiting for its answer means waiting forever.
- Left ticked (**Hold back**), the service waits on the waiting list and travels
  in a later envoi with its own service dates. Unticked, it is claimed now and
  your decision is recorded with your name and the date (filter **Risk
  accepted** on the waiting list).
- **Hold all back** and **Claim all anyway** tick or untick everything at once.
- **Confirm and generate** applies your choices and builds the batches.

![Services at risk of refusal window with the Hold back toggles, the agreement request status, Hold all back and Confirm and generate](../../assets/screenshots/efact/efact-prestations-risque-refus.webp)

Residents whose insurability (MDA) is not confirmed are held back on their own
at generation (**Awaiting insurability (MDA)**), and released at a later
generation once the MDA confirms coverage.

:::{admonition} One batch per union of mutualities
:class: note
Sendings are grouped **per union** (the big OA families), not per small
individual mutuality: **100** (National Alliance), **300** (Solidaris),
**500** (National Union), **600** (CAAMI), **900** (HR Rail)… WideCare takes
care of the grouping.
:::

Each batch line shows:

- the **OA** and its **code**;
- the batch **reference** (e.g. `EF/2026/…`) and the billing **month**;
- the **MDA** state;
- the batch **status**: **Draft**, **Ready**, **Sent (platform)** (delivered to
  the platform, not yet to the insurer), **Transmitted (OA)**, **Acknowledged
  (OA)**, **Partial Reject**, **Reliquat created**, **Rejected**, **Error**,
  **Settled** or **Closed**;
- the **amounts**: invoiced, accepted, refused;
- in case of refusal, the rejection **code** and **reason**.

## 5. Create the invoices (Generated → Invoiced)

Once the eFact is built, click **Create Invoices**. WideCare creates the
**resident invoices** (share charged to the resident / the family) in
**draft**: check them, then **Confirm** them. The period becomes **Invoiced**.

The **mutuality share** is not invoiced here: it leaves in the eFact batches.
Once the insurer has settled a batch, its accounting document is created from
the **To invoice** list of eFact (**Create accounting documents** in the
Actions menu).

You can still **Reset to Draft** as long as you have not sent the eFact, if a
correction is needed.

## 6. The pre-send checks

Before a batch leaves, WideCare inspects it against everything it can verify
**without asking the insurer**. A batch in Draft or Ready carries a **Checks**
button: green **Checks OK**, or red with the number of problems found.

Opening it lists one row per problem, with the resident concerned (or *"(whole
batch)"*), a **Severity**, the reject the insurer would return, and a **What to
do** column.

![Pre-send checks list of a batch with one problem per row, its severity badge and what to do](../../assets/screenshots/efact/efact-controles-liste.webp)

| Severity | Meaning |
|---|---|
| **Blocking** | The send is refused, whatever the environment. |
| **Blocking in production** | Tolerated while testing, refused in production. |
| **Warning** | Deserves a look; never stops the send. |
| **Information** | Neither wrong nor risky: a decision already taken (services excluded, credit notes left out), shown so it is not forgotten. |

The batch also shows a **Chance of passing without a reject**. A blocking check
puts it at 0. Otherwise it starts from how your real envois to that insurer
fared, and drops for each warning; the detail below it shows every term.

![Ready eFact batch with its Checks button and its Chance of passing without a reject](../../assets/screenshots/efact/efact-controles-chance.webp)

:::{admonition} A refused send is the feature working
:class: important

If the send is refused, that is deliberate. Every transmission consumes a
**mailing number**, and a batch sent with a known defect comes back as a
rejection that has burned that number for nothing. Fix the cause, regenerate the
message, send again.
:::

### What the checks look for

| Problem | Why the insurer would reject it | What to do |
|---|---|---|
| **Message not generated** | There is no file to send. | Click **Generate message**. |
| **Period ≠ billed days** | The billed period spans more days than it bills (reject **302240**). | Regenerate the **billing period**, not the batch — the allowance is then split around the absence. |
| **Forfait past intervention end** | The line bills beyond the death or departure date. | Regenerate the period, or issue a credit note. |
| **Future-dated billing** | The last billed day has not elapsed (reject **300610 / 500610**). | Transmit once the month is over (M+1). |
| **Union code instead of a member fund** | Billed under a federation code; the insurer wants the member fund. | Re-run the MDA, or assign a member fund to the resident. |
| **Insurability not confirmed** | No usable MDA covering the billed period. | Click **Re-run MDA** on the batch. |
| **Not insured per MDA** | The insurer answered *"not insured"* for the period. | Use **Put non-insured on the waiting list** (see below). |
| **CT1/CT2 would be sent empty** | The titularity codes resolve to zeros (reject **202703**). | Re-run the MDA for the billed period, then regenerate the message. |
| **Insurability comes from a STUB run** | A simulated MDA **fabricates** the titularity codes. | Run a real MDA, then regenerate the message. |
| **Insurability from the test environment** | The MDA was obtained in acceptance; test answers carry fictitious data. | Re-run the MDA in production, then regenerate the message. |
| **Insurability answer is N days old for a period still running** *(warning)* | Billing ahead: the titularity may have changed since. | Re-run the MDA before sending. |
| **Latest MDA failed — insurability is stale** *(warning)* | What is displayed is left over from an older successful run. | Settle the cause with the insurer, then re-run the MDA. |
| **Resident resolves to another federation** | The resident's mutuality belongs to another union than the batch's. | Check the resident's mutuality and re-run a real MDA for the billed period, then regenerate the message. |
| **No CM contact point (PUC) for this resident** | CM routes its invoices through two contact points (134 FR, 120 NL); the resident's is not set. | Set **CM Contact Point (PUC)** on the resident, or the establishment default on its region profile. |
| **Same service billed N times** | The same service appears twice for the same resident and days. | Regenerate the batch; delete any duplicate added by hand. |
| **Corrective invoice with nothing to reference** | A credit line must name the invoice and envoi it corrects; nothing is found. | Regenerate the batch. A real correction is raised from the envoi that carried the original invoice. |
| **Supplements without a forfait — not billed** *(warning)* | ET50 supplements cannot leave without the resident's forfait: they are left out of the file. | Bill the resident's forfait for the period (check their mutuality and stay), then regenerate the message. |
| **No OA agreement in force for the billed period** *(warning)* | The insurer has agreed to nothing for the period: the usual cause of a **300448** reject. | Get the agreement decision recorded, or hold the service back. Billing anyway is legitimate when the agreement is still in flight. |
| **Billed category differs from the OA agreement** | The agreement in force grants another Katz category than the one billed. | Regenerate the eFact: it re-bills at the agreed category. File a category change only if your category is the right one. |
| **Billed window starts before the declared admission** | Days are claimed before the admission date declared to the insurer. | Check the stay: its start date may be wrong, or the month should not be billed. Then regenerate the eFact. |
| **Sector not licensed for this INAMI number** | The service's sector (MR, MRS…) is billed under an approval that does not license it. | Record the sector on the approval whose INAMI number licenses it (tab **Sectors**), then regenerate the eFact. |
| **Billed window contradicts a recorded absence** | The line claims days the recorded absences exclude (rejects **300545 / 302240**). | Correct the line (pencil, pre-filled from the absence) or fix the absence, then regenerate the message. |
| **Service not linked to a stay** *(warning)* / **No forfait code for this category in its sector** | Without a stay, or for a category its sector does not bill, the envoi would use another sector's pseudo-code. | Link the service to the resident's stay; for the category, check the evaluation and agreement, then regenerate. |
| **Credit note and re-invoice split across envois** / **Re-invoice without its credit note** | The two halves of a correction must travel together. | Release both halves for the same month, or take this one out until its partner is ready. |
| **Credit notes left out of this envoi** *(information)* | Some credit lines are not in the envoi; sending them would reject the whole file. | Nothing, unless the reason given is wrong. |
| **Services excluded from eFact** *(information)* | Services taken out on purpose that will not be claimed again. | Nothing, unless one was excluded by mistake. |

The wording above is the check's **Problem**; its **What to do** column on
screen gives the exact action for your case.

## 7. Insurability coverage and held services

Each batch carries an **MDA Coverage** badge — **OK**, **Partial (not
insured)**, **Missing** or **Pending** — with a count of the residents that can
actually be sent (*"5/7 sendable"*). The same indicator appears in the period's
eHealth tab.

The **Send** button stays hidden until coverage is **OK**. When part of the
batch would make the envoi rejectable, you do not have to choose between
delaying everyone and sending a file you know will be rejected:

- **Hold back what blocks the envoi** — the main button as soon as a service
  blocks. It moves every service the insurer would reject (MDA answered *"not
  insured"*, or OA agreement still awaited) to the waiting list, each with the
  reason that will release it. The rest of the envoi can then be sent.
- **Put non-insured on the waiting list** — the narrower gesture: only the
  services the MDA answered *"not insured"* for.
- **Re-run MDA** (eHealth managers) — asks the insurers again for the residents
  that need it. The requests are queued and sent one at a time: a banner
  **Insurability refresh in progress** counts the residents still queued. Click
  **Refresh** to update it, then regenerate the message once the queue is
  empty.

![Draft eFact batch blocked by a not-insured resident, with the Hold back what blocks the envoi and Put non-insured on the waiting list buttons](../../assets/screenshots/efact/efact-retenir-bloquant.webp)

The held services leave with a later envoi, with their own dates, once the
insurer has answered — see [Services on hold (eFact waiting list)](efact-attente.md).

:::{admonition} Batches held before the waiting list
:class: note

A batch held as a whole (state shown by the **Held batch** banner) dates from
before the waiting list. **Release Held** puts it back into circulation once
coverage is **OK**; the lines of a resident whose fund changed are rerouted to
the batch of the right insurer. New generations no longer create held batches.
:::

## 8. Send and follow the responses

Once a batch is **Ready** and its checks are clean, click **Send**. The **Send
to OA** window asks when:

- **Send now** — transmits at once.
- **Schedule the send** — puts the batch in the send queue with a **Do not send
  before** time. Several insurers only process during office hours: the batch
  then leaves on its own at the first run of the queue after that time (the
  queue runs every 2 minutes).

![Send to OA window with Send now, Schedule the send and the Do not send before time](../../assets/screenshots/efact/efact-envoyer-oa.webp)

A queued batch shows **Cancel scheduled send** to take it out of the queue. The
list's filters **In send queue** and **Scheduled for later** find them. To send
several batches at once, select them in the **eFact Batches** list and click
**Generate + send (batch)**: the message of each draft batch is generated, then
the same window asks now or later. From the **eFact Cockpit**, **Send all**
does the same for every batch still to send.

On a **Draft** or **Ready** batch, **Refresh** (eHealth managers) re-syncs it
with the current billing: residents who no longer belong to this insurer are
removed, and the batch goes back to draft.

The response cycle is automatic:

1. **Sent (platform)** — the file reached the MyCareNet / WalCareNet platform,
   not yet the insurer. **Transmitted (OA)** follows when the platform has
   delivered it.
2. **Acknowledgement of receipt (931000)** — **Acknowledged (OA)**: the OA
   confirms having **received** the batch and passed the first check. **This is
   normal: there is nothing to resend, wait for the settlement** (a few days).
3. **Notification with warnings (920098)** or **global rejection (920099)** —
   where applicable: either the batch is accepted despite minor errors, or the
   whole batch is refused (**Rejected**, to fix and resend).
4. **Settlement (920900)** — the final result: **accepted** and/or
   **rejected** amounts (**Settled** or **Partial Reject**). WideCare
   **reconciles** the responses and updates each batch (rejection code and
   reason). **Process Response** fetches the answers on demand.

:::{admonition} Handling a rejection
:class: warning
If the whole batch is **rejected**, the rejection **code** and **reason** tell
you why (insurability, allowance, dates…). Fix the cause, then **Retransmit**:
the same envoi is posted again, with the same mailing number. The **Resends**
counter keeps track of retransmissions to avoid duplicates.

If only some services are refused (**Partial Reject**), click **Put refused
services on the waiting list**: correct them there, and the next envoi to that
insurer claims them again. Details: [eFact rejections](efact-rejets.md).
:::

## 9. The eFact Cockpit

From a period or a dashboard card, the **eFact Cockpit** offers a **steering
view**: the state of all batches and sendings at a glance — transmitted,
accepted, rejected, pending. It is the ideal screen to **follow a monthly
campaign** and spot what is blocking.

## 10. Credit notes and regularisations

When a resident **leaves** or **dies** during an already invoiced month, part
of the accommodation or the allowance was **over-invoiced**. WideCare detects
it and lists it in the period's **Corrections pending** banner:

- on the resident side, **Refresh** raises the corrective document;
- on the mutuality side, an eHealth manager clicks **Prepare the due credit
  notes**. The credit notes (with their corrected re-invoice) go to the waiting
  list: check the amounts, click **Ready for the next envoi**, and they leave
  with the next ordinary envoi. There is no separate corrective batch.

Details: [Correcting an already-settled sending](efact-corrections.md) and
[Services on hold (eFact waiting list)](efact-attente.md).

## 11. Where to find eFact

In the **eHealth** application:

- **eFact → To Handle → Cockpit** — the stacks of work: to send, awaiting the
  insurer, to correct, to reconcile.
- **eFact → To Handle → eFact Control** — every batch, grouped by approval and
  state: awaiting an answer, overdue, resent, regenerated but not transmitted.
- **eFact → To Handle → To invoice** — settled batches to book in the accounts.
- **eFact → To Handle → Services on hold** — the waiting list.
- **eFact → Batches and Settlements → eFact Batches**, **eFact Lines** and
  **eFact Settlements**.
- **Configuration → eFact Tools** (eHealth managers): **eFact Decoder** (reads
  an eFact file zone by zone), **eFact Queue** (the messages waiting in the
  insurers' mailbox) and **Recover eFact queue** (reads that mailbox again
  without removing anything from it).

## Prerequisites

:::{admonition} To check before sending
:class: warning
- **Insurability (MDA)** requested for the period (**Check MDA**).
- Correct **mutuality** on each resident.
- A **Katz** assessment for every resident billed to a mutuality.
- Active **eHealth certificate**.
:::

## Key points to remember

- The period always follows the order **Draft → Generated → Invoiced → Closed**.
- **Check before invoicing**: handle every self-check message.
- **Check MDA, then Generate eFact, then Create Invoices** — no third-party
  payment without valid insurability.
- **One eFact batch per union** of mutualities, not per mutuality.
- The sending deadline was **abolished**, but send as soon as the month is
  billed: the insurer's payment deadline runs from the sending.
- A **rejection** is fixed then **resent** — the Resends counter avoids
  duplicates.
- **One envoi per month per insurer**: what cannot leave now waits on
  **Services on hold** and leaves with the next ordinary envoi.
