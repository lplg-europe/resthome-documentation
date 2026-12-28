---
modules: [l10n_health_be_efact, l10n_health_be_perdiem_ehealth]
howto_auto: true
sectors: [mr, csj]
---

# Payment tracking and settlement reconciliation

:::{rh-description}
Check whether the health insurer paid your nursing home (MR/MRS) lump sums: read the settlement (920900), reconcile it automatically and chase overdue OAs.
:::

:::{rh-faq}
What is the difference between the acknowledgement of receipt (931000) and the settlement (920900)?
: The acknowledgement (931000) only confirms that the insurer received your batch and passed the first check — nothing has been paid yet. The settlement (920900) is the final result: it shows, line by line, what is accepted and what is rejected, and serves as a payment notice under Account C. Until the settlement arrives, no amount is final.

How can I tell whether an eFact batch has been paid in WideCare?
: Open the batch: the Payment group of its Info tab shows Paid, the payment reference and the amount. Under Account C, as soon as the settlement carries a real payment reference, WideCare marks the batch Paid automatically. For an overview, the eFact Cockpit gathers the settled batches not yet reconciled and the overdue OAs.

What does it mean to "reconcile" a settlement?
: Reconciling means confirming that the money announced by the settlement has actually been received. WideCare automatically matches each settlement to its batch; you confirm receipt by opening the settlement and clicking Mark Reconciled. The Cockpit's To reconcile stack, however, follows the batch's Paid box: a batch leaves it on its own when the settlement carries a payment reference and a positive amount, or when a manager uses Mark paid.

An insurer is late paying: can I claim late-payment interest?
: Yes. Every sent batch is eligible: the former condition of sending by the 20th of the following month fell with that deadline, which was abolished. The OA must pay by the end of the 2nd month following submission; beyond that, WideCare calculates the late-payment interest (accepted amount × legal rate × days late / 365). The legal rate is set in the eHealth settings.

The settlement shows both accepted AND rejected amounts: what should I do?
: This is a partial rejection: the accepted part is paid, the refused services must be corrected. WideCare puts them back on the eFact waiting list (Services on hold) and lists them in the Cockpit's Rejected lines list; you correct them there, and the next sending to that insurer claims them again. On the batch, Put refused services on the waiting list closes it.

Where can I see the list of all settlements and responses received from the OAs?
: The eFact Cockpit offers the OA retrievals list: all retrieved messages (acknowledgements, settlements, rejections), filterable by OA, month and type, with XLSX export. The eFact Settlements list, in contrast, shows only the settlements (920900).
:::

Once your lump sums have been sent via [eFact](efact.md), the real question
remains: **"have I been paid?"**. This page explains how WideCare answers it,
from the automatically reconciled **settlement (920900)** to **chasing overdue
insurers (OA)**.

You'll find everything in the **eHealth → eFact** app:

- the **Cockpit** — your "what to do now" control board;
- **eFact Settlements** — the list of **settlements** received;
- **eFact Batches** — each batch and the **Payment** group of its **Info** tab.

:::{admonition} Acknowledgement of receipt ≠ settlement
:class: info

Don't confuse the two OA responses. The **acknowledgement of receipt
(931000)** just says "received". The **settlement (920900)** says "here is
what I'm paying". It's the settlement that matters for the money.
:::

## Acknowledgement (931000) or settlement (920900): how to tell them apart

| Response | What it means | Is there a payment? |
|---|---|---|
| **Acknowledgement of receipt (931000)** | The OA has **received** your batch and passed the first format check. | No — nothing is decided yet. You must wait for the settlement. |
| **Settlement (920900)** | The **final result**, line by line: **accepted** and **rejected** amounts. Under Account C, it **serves as a payment notice**. | Yes — this is where what is actually paid appears. |

:::{admonition} Account C (Wallonia / AViQ)
:class: note

Since 2025, Walloon MR/MRS billing operates under **Account C**: the OA pays
and **the settlement acts as a payment notice**. The settlement therefore
carries the **payment reference** and the **amount**, but **no payment date**
(the format doesn't provide for one). WideCare never fabricates a date: it
stays empty until a real bank date is entered.
:::

## 1. The settlement (920900) reconciled automatically

When a settlement comes back from the OA (via automatic retrieval or a batch's
**Process Response** button), WideCare **reconciles it on its own**, with no
input from you:

1. it creates a **Settlement** record attached to the batch;
2. it **re-links each line** of the settlement to the billed line of the right
   resident (by NISS and amount);
3. it marks each line **accepted** or **rejected**; an accepted lump sum is not
   repeated in the settlement, so **any line not mentioned is deemed accepted**
   (AViQ rule);
4. it **updates the batch status**: **Settled** (all accepted), **Rejected**
   (all rejected) or **Partial Reject** (a mix, or a partial settlement awaiting
   the rest);
5. if lines are refused, it **puts the refused services back on the eFact
   waiting list**, **Services on hold**. No second file is built, since an
   insurer accepts one sending per month: you correct the services there and the
   next sending to that insurer claims them again — see [eFact
   rejections](efact-rejets.md) and [Electronic invoicing (eFact)](efact.md).

On a **Partial Reject** batch, **Put refused services on the waiting list**
confirms the hand-over and **closes** the batch: it then reads **Settled**, while
its refused amount and its settlement stay on file. The button appears once every
line has its answer: some insurers settle one sending in several parts, and until
then **Process Response** fetches the next one.

Under Account C, as soon as the settlement carries a **real payment reference**
and a **positive accepted amount**, the batch is marked **Paid** automatically.
A fully rejected settlement (€0 accepted) carries a reference but pays nothing —
so it is **not** marked paid.

## 2. The eFact Settlements screen (the settlements)

Menu **eHealth → eFact → Batches and Settlements → eFact Settlements**. This is the list of all
**settlements (920900)** received, one per payment.

The list shows: the **reference**, the **batch** concerned, the **receipt
date**, the **Total Accepted**, the **Total Rejected**, the amount **Paid per
statement** and the **payment reference**, plus a **status** badge.

![eFact settlements list: one row per settlement with the batch, receipt date, accepted, rejected and paid amounts, payment reference and status badge](../../assets/screenshots/ehealth/10-efact-decomptes.webp)

Open a settlement for the details. The screen is **read-only** (nothing is
entered by hand) and follows three states:

| State | Meaning |
|---|---|
| **Received** | The settlement has just arrived. |
| **Processed** | Its lines have been allocated to the batch. WideCare does this step **automatically** on receipt. |
| **Reconciled** | You have **confirmed** that the money was actually received. |

- The **Process** button appears only if a settlement has stayed in *Received*
  without processing — click it to allocate the lines.
- The **Mark Reconciled** button confirms receipt of the payment once verified
  on your bank statement. It changes the state of the settlement only: the batch
  leaves the Cockpit's **To reconcile** stack when it is **Paid** (see below).

The **Lines** tab details, line by line: no., resident, amount claimed,
accepted, rejected, the **Accepted** checkbox, and — in case of refusal — the
**code** and **rejection reason**. Rejected lines stand out in red.

:::{admonition} Read the settlement as the OA sent it
:class: tip

A **Decoded 920900** button (reserved for eHealth managers) shows the raw
settlement file, zone by zone, to check a value as close to the source as
possible.
:::

## 3. A batch's payment status

On a batch ([eFact batches](efact.md)), once the batch has been sent, the
**Payment** group of the **Info** tab summarizes the payment status:

- **Paid** — the checkbox turns green when the batch is paid;
- **Payment Reference** — the OA's payment reference;
- **Payment Date** — the date (often empty under Account C, see above);
- **Paid per statement** — the amount paid, as the settlement gives it.

:::{admonition} Marking paid manually
:class: info

Some OAs pay without a usable payment reference in the settlement. An eHealth
manager can then enable **Marked Paid Manually** on the batch, or select several
batches in the list and click **Mark paid**, to attest to a payment received
outside the flow. This is what takes them out of the **To reconcile** stack.
:::

### What the whole invoice still owes

A batch is often one link of a chain: the original, a resend, a correction. The
**Amounts** group adds up the **whole thread**, so a resend shows what its invoice
still owes, not only its own slice:

- **Claimed (thread)** — what was claimed from the OA for this invoice, counted from
  the day it leaves: an envoi still being prepared claims nothing yet;
- **Paid per statement (thread)** — what the settlements paid;
- **Reintroduced later (thread)** — the refused services that the envoi of another
  month claims from now on: they are due there;
- **Written off (thread)** — what was given up;
- **Outstanding (thread)** — what is still expected.

The five add up: claimed = paid + reintroduced later + written off + outstanding.
The batch list, the Cockpit and the billing dashboard show the same figures.

![Batch Amounts group with what was claimed, paid and still outstanding for the whole thread, and the write-off button](../../assets/screenshots/efact/paiement-fil-montants.webp)


Sometimes the balance will never come in because it was **never owed** — days
billed before a hospitalisation or a leave was recorded, typically. Click **This
balance is not due — write it off**: the assistant shows what was **Claimed from
the OA**, what was **Paid per statement** and what is left **To correct**. Enter the
**Amount not due** and a **Reason**, then click **Write off**. Nothing sent to the
OA is cancelled: the thread simply stops reporting a debt that does not exist, and
the batch shows the amount **Written off (not due)** with its **Write-off
reason**.

![Write-off window with what was claimed, paid and left to correct, the amount not due, the reason and Write off](../../assets/screenshots/efact/paiement-classer-solde.webp)


A **Status** box shows in a badge what the batch is waiting for: *Awaiting OA
response*, *Awaiting settlement (920900)*, *Complete* or *Rejected*. When a
batch is **settled**, the **Close envoi** button lets you file it away for good.

In the batch list, the **Paid** / **Unpaid** filters and the optional **Payment
Ref.**, **Payment Date**, **Paid per statement** columns help you take stock month by
month.

## 4. Booking the sending in the accounts

A third-party-payer claim travels over the health network and **posts nothing in
your books**. Without a deliberate step, the entire insurer revenue stream would
be invisible to accounting.

On a **Settled** or **Closed** batch — and on the accepted part of a **Partial
Reject** or **Reliquat created** batch — **Create Accounting Document** books it as
a customer invoice towards the insurer, in the INAMI journal. The services of the
sending are carried over **grouped by resident**, each with its own income
account.

:::{admonition} Only once the insurer has settled
:class: important

The button appears only once the insurer has answered with a settlement, and
that is the point: before the settlement the amount is not final. WideCare books **what the insurer
actually accepted**, line by line — a service accepted for less than claimed is
booked at the accepted amount, and one ventilated down to zero is not booked at
all.
:::

A [credit note](efact-corrections.md) leaves inside an ordinary sending and
lowers what that sending books. A sending whose total gives money back to the
insurer is booked as a **refund** rather than an invoice.

Once created, the document is reachable from the batch, and the batch from the
document — so an accountant looking at a line in the INAMI journal can trace it
back to the sending that produced it.

:::{admonition} Booking twice is refused
:class: note

A batch already carrying a live accounting document cannot be booked again:
WideCare names the existing document and asks you to cancel it first. If nothing
was accepted on the sending, there is nothing to book and the action says so
rather than creating an empty document.
:::

## 5. The eFact Cockpit: "have I been paid?" at a glance

Menu **eHealth → eFact → To Handle → Cockpit** (also accessible from a period or a
dashboard card). The Cockpit organizes all the work into **action stacks**,
each with an amount, a counter and its buttons:

- **To send** — **Send all** (eHealth managers) builds the file of every sending
  still to send and transmits them; a sending whose pre-send checks fail stays
  behind, and the report says how many;
- **Awaiting OA** — **Fetch responses** and, when some answers are late, **View
  overdue**;
- **To correct** — the sendings to correct and resend;
- **To reconcile** and **OA payments overdue** — see below;
- **Settlements received** — the money collected: **View settlements** opens the
  settlements, **Where is the money** the tables by period and by OA.

Above the stacks, buttons open the **Rejected lines**, the sendings **Held
(MDA)**, the **Send errors**, the **Stub sends** (simulated sendings, when there
are any), the **Services on hold** and the **OA retrievals**.

The filters of the batch list carry the names of the stacks and show the same
batches.

Three stacks answer the payment question directly.

![eFact Cockpit with its top buttons and the action stacks, with Send all, View settlements and the rejects by cause](../../assets/screenshots/efact/paiement-cockpit.webp)

- **To reconcile** — the batches **accepted** by the OA whose **Paid** box is not
  ticked yet. A batch refused in part comes here once its refused part is resent
  or written off. When some payments are late, the card says how many.
  The total expected amount is shown; the **Reconcile payments** button opens the
  list. A batch leaves this stack when it becomes **Paid**: on its own when the
  settlement carries a real payment reference and a positive amount, otherwise
  with **Mark paid**.
- **OA payments overdue** — among the batches still unpaid, those whose **OA
  payment deadline has passed**, with the amount to chase. See chasing below.
- **Rejected lines** — the **worklist** of rejected lines still to be resent
  (resident + code + amount), filterable by cause, OA and month.

Two markers round out the picture:

- **OA retrievals** — the **complete log** of everything the OA has returned:
  acknowledgements, settlements and rejections, filterable by OA, month and
  type, with an **Export XLSX** button.
- **Rejects by cause** — a table that groups the rejected lines **by reason**,
  to tackle the systemic cause rather than line by line.

:::{admonition} Fetch the responses
:class: tip

If batches stay pending, the **Fetch responses** button queries the OA platform
and updates the statuses. WideCare also fetches the responses on its own **every
8 hours**; this button forces an immediate check.
:::

## 6. Chasing an overdue OA

The **OA payments overdue** stack lists the batches **accepted** by the OA but
**unpaid** beyond the OA payment deadline. The **Chase (by
OA)** button opens these batches **grouped by insurer**: you immediately see
**who to chase** and **for how much** (the accepted total is summed per OA).

To write to the OA, open the batch and click **Contact OA** in the message bar at
the bottom of the form, next to **Log note**: it prepares an e-mail to the right
billing correspondent.

## 7. Late-payment interest (moratory interest)

A batch paid too late may entitle you to **late-payment interest**. WideCare
applies the regional rule:

- every **sent** batch is eligible: the former condition of sending by the
  20th of the following month fell with that deadline, which was abolished;
- the OA must pay **by the end of the 2nd month following submission**: this is
  the **OA Payment Deadline**;
- past this date, interest accrues, calculated as:
  **accepted amount × annual legal rate × days late / 365**.

On the batch, as soon as the deadline has passed and the batch is still unpaid,
a **Late-payment interest (OA)** group appears with the **deadline**, the **days
late** and the **interest due**. The batch list offers the **OA payments
overdue** filter and an **OA Pay Deadline** column (in red if passed).

:::{admonition} Enter the legal rate
:class: warning

The calculation stays at **0 as long as the legal rate is not entered**. Enter
the **annual legal interest rate** published under **eHealth → Configuration → General → Settings**,
setting **Legal Interest Rate (%)** — see [eHealth settings](../reglages-ehealth.md).
This is a value **specific to your establishment / to the current year**.
:::

## Key points to remember

- The **acknowledgement (931000)** pays nothing; only the **settlement
  (920900)** tells you what is actually paid.
- WideCare **reconciles the settlement automatically**: lines allocated, batch
  status updated, refused services put back on the waiting list.
- Under **Account C**, a settlement with a real payment reference marks the
  batch **Paid** automatically (the payment date may stay empty).
- **Reconciling** a settlement (**Mark Reconciled**) means confirming the money
  received; the Cockpit's **To reconcile** stack follows the batch's **Paid**
  box, and the **OAs to chase** sit next to it.
- A balance that was never owed is closed with **This balance is not due — write
  it off**.
- **Late-payment interest** is only calculated after entering the **legal rate**
  in the eHealth settings.

## Further reading

- [Electronic billing (eFact)](efact.md)
- [eFact rejections — causes and solutions](efact-rejets.md)
- [Billing a month](../../facturation/facturer-un-mois.md)
- [eHealth settings](../reglages-ehealth.md)
- [eHealth overview](index.md)
