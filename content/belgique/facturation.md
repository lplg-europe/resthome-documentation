---
modules: [resthome_mr_billing, l10n_health_be_perdiem_ehealth, l10n_health_be_efact, l10n_health_be_perdiem_billing, resthome_mr_ehealth, l10n_health_be_mda, resthome_be, l10n_health_be_bank_coda]
sectors: [mr, csj]
---

# Billing a month in Belgium

:::{rh-description}
What Belgium adds to the monthly billing in WideCare: the INAMI allowance and its pseudo-codes, the mutuality and resident shares, MDA and eFact at month-end, absences and departures seen by the INAMI, the CODA bank files and the CPAS.
:::

:::{rh-faq}
In what order do I bill a month in Belgium?
: Generate → Check MDA → Generate eFact → Create Invoices → confirm the invoices → send the batches and track the responses → Close Period. On the period, the next step is always the highlighted button on the left.

Why must the MDA come before the eFact?
: Because the MDA determines the health insurance fund and the insurability of each resident. Sending the eFact before it means billing the wrong insurer, and the batch comes back rejected. You can also run a batch MDA at the start of the month, before generating: the generation wizard then loads its results.

Can I make corrections after billing?
: As long as the eFact has not been sent, you can set the period back to draft. After sending, correct through a credit note: on the mutuality side it waits on the eFact waiting list (**Services on hold**) and leaves with the next ordinary envoi — an insurer accepts one envoi per month.

How does an absence affect the INAMI allowance?
: The allowance is computed on presence days, so an absence reduces it for the days concerned. The departure and return times (Brussels time) decide whether those two days count: leaving at noon or later, or coming back before noon — before 14:00 from a hospitalisation — still counts as a present day. That is why the exact times matter.

Which absences must be reported to the health insurance fund?
: An absence of more than 72 hours, or any hospitalisation. WideCare prepares an Annexe 11 departure notification for every absence and an Annexe 7 readmission at the return: send those the rule requires.

Is the health insurance fund notified of a departure or a death?
: Yes. Closing the stay prepares an Annexe 11 departure notification to the health insurance fund.

Is the INAMI allowance split between the debtors?
: No. Split billing only divides the resident's share — accommodation and supplements. The INAMI allowance goes to the health insurance fund through eFact, in full.

Can a CPAS be one of the debtors?
: Yes. A CPAS that pays part of the resident's share is added as a debtor in split billing, with its percentage; a CPAS that pays everything is set as the resident's billing contact.

Is there a deadline to send the eFact?
: No longer: the former "20th of the following month" sending deadline was abolished. What still runs is the insurer's payment deadline, which opens the right to late-payment interest — see [Payment tracking](ehealth/efact-paiements.md).

What happens to a resident without a validated Katz?
: Their accommodation is billed, but no INAMI allowance: the period shows **No Katz** on their row and its thread names them. Validate their Katz: the months still open update on their own when **Automatic billing refresh** is on.
:::

The monthly billing described in [Billing](../facturation/index.md) is the same
in every country. This page gathers what **Belgium** adds to it: the **INAMI
allowance** billed to the health insurance fund, the **eHealth** exchanges that
carry it (MDA, eFact, eAgreement), the rules the INAMI applies to absences and
departures, and the **CPAS**.

Each section links to the Belgian page that details the subject.

## Two shares on every invoice

In a Belgian nursing home (**MR** or **MRS**), each month is billed in two
flows, over the same billing period:

- the **mutuality share** — the **[INAMI dependency allowance](forfait-inami.md)**,
  covered 100% by the health insurance fund (third-party payer) and sent
  electronically through **[eFact](ehealth/efact.md)**;
- the **resident's share** — accommodation, supplements and supplement
  agreements, care services, medication, adjusted for absences → standard
  invoices, to the resident, their family or a
  [CPAS](cpas.md).

The allowance is billed under **pseudo-codes**, not under a price list of your
own: the eFact sends the care flat-rate under its pseudo-code — for example
**123015** for category **O** in MR, while the MRS series starts at **120016**
(category **B**). The product carries it in its **Pseudo-code** field. The
[expense note (Annexe 12)](note-de-frais-annexe12.md) prints the INAMI
nomenclature number instead (**770501** for category **O**, up to **770545**
for **Cd**). The amount is the **same
for every Katz category** under the AViQ rates; the category declares the
dependency profile to the health insurance fund. Details and rates:
[The INAMI dependency allowance](forfait-inami.md).

:::{admonition} MR and MRS
:class: note

In Belgium, the sectors a home is licensed for are **MR** (rest home) and
**MRS** (rest and care home). The **stay type** shown on the resident cards of
the **Supplements** app, and its **MR** / **MRS** filters, are these two
sectors. A supplement convention survives an **MR ↔ MRS** transfer.
:::

## The month, step by step, on the Belgian side

The common guide [Billing a month, step by step](../facturation/facturer-un-mois.md)
gives the sequence common to every country. In Belgium, it gains its eHealth
steps:

1. **Open the period** in **Billing → Facturation → Periods → Billing Periods**.
   On the 1st of each month, WideCare creates the previous month's period if it
   is missing and, as long as it has no eFact batch, gives the eHealth managers a
   to-do **eFact: bill …** on it.
2. **Generate** — in the **Generate Billing** window, **Load MDA Success** (and
   **Load MDA Pending**) pre-fill the residents whose insurability was already
   checked, for instance by a batch MDA run at the start of the month. The
   allowance is computed on the days of presence over the **INAMI intervention
   period**, with the billed Katz category. The period becomes **Generated**. A
   resident without a validated Katz gets no allowance: their row shows **No
   Katz**, and the thread asks you to validate their Katz; the months still
   open update on their own when **Automatic billing refresh** is on.
3. **Check insurability** — click **Check MDA**: one request per resident of the
   period, sent as a batch. The step is done as soon as every resident billed to
   a mutuality has a request — the responses may come later. Fix the flagged
   cases (wrong mutuality, loss of insurability); **Retry Failed MDA** resends
   the requests that ended in an error. See [Insurability (MDA)](ehealth/mda.md).
4. **Generate eFact** — in the **Generate eFact Batches** window, click
   **Generate Batches**: WideCare builds the eFact **batches** from the
   period's mutuality lines, grouped **by union** of mutualities. A resident
   with no Katz assessment blocks this step. If some services are billed under
   an admission the insurer has not confirmed yet, the **Services at risk of
   refusal** window asks first whether to hold them back or claim them anyway. Residents left out of the eFact —
   no NISS, no mutuality, no billable day — are named with the reason and the
   amount, so nobody disappears silently.
5. **Create Invoices** — the resident's share becomes **draft** invoices; check
   them, then **Confirm** them. The period becomes **Invoiced**.
6. **Send** — open **eHealth → eFact → To Handle → Cockpit** (or the batches) and click
   **Send all**, or send batch by batch. The submissions go out to the insurers
   through the eHealth network.
7. **Track the responses** — click **Fetch responses** to bring back the
   acknowledgements and settlements. Each batch moves through **Sent
   (platform) → Transmitted (OA) → Acknowledged (OA) → Settled**, or
   **Partial Reject** / **Rejected**. A rejected batch is fixed, then sent
   again with **Retransmit**; the services refused in a partial reject go to the
   waiting list, and leave corrected with the next envoi.
8. **Close Period** — possible once no invoice is left in draft, every batch has
   reached a final outcome, no mutuality line is outside a batch and every
   service refused by the insurer has been corrected.
9. **Print the expense notes** — [Annexe 12](note-de-frais-annexe12.md),
   individual and summary, once the month is billed.

The period points at the next step itself: its highlighted button (and the
**To do** column of the **Billing Periods** list) reads **Check insurability
(MDA)**, then **Generate the eFact envoi**, then **Create the invoices**. The
order is advice, not a lock: **Check MDA** and **Generate eFact** stay available
on an **Invoiced** period, for a resident added late or a batch rebuilt.

The screens, the pre-send checks and the advanced buttons are described in
[Electronic invoicing (eFact)](ehealth/efact.md); the whole journey from
admission to payment is in [The billing journey](parcours-facturation.md).

## The month-end checklist, eHealth side

The [Month-end checklist](../facturation/checklist-fin-de-mois.md) applies as is.
In Belgium, it gains the following eHealth steps.

### Insurability (MDA)

Run the **batch MDA** for the month: it confirms who is insured and, above all,
**which mutuality actually responds**. A resident who changed fund without
telling you is caught here — not by an eFact rejection three weeks later.

- Every resident must reach the **Success** status.
- Handle the **Not insured** cases: their share goes to the resident, not to the
  mutuality.
- Retry the **errors** and the **no-responses** — on the period, **Retry
  Failed MDA** resends the requests that ended in an error.

→ [Insurability (MDA)](ehealth/mda.md) · [MDA errors](ehealth/mda-erreurs.md)

:::{admonition} The single most useful step
:class: tip

Most eFact rejections come from a wrong mutuality or a lost insurability.
Running a batch MDA at the **start** of the month (**eHealth → Insurability →
MDA Batches**), then **Check MDA** on the generated period for anyone left,
removes that whole class of problems before the eFact leaves.
:::

### Katz assessments

The billed Katz category is the profile declared to the mutuality with the
allowance. A resident without a validated assessment gets **no allowance** at
all; a validated one stays in force until a new one replaces it. The period's **Katz à
faire** counter lists them; the billing dashboard counts the **Katz to assess**.

→ [The Katz assessment](katz.md) · [The INAMI dependency allowance](forfait-inami.md)

### eFact batches and responses

**Generate eFact** builds one batch per insurer (per union of mutualities),
right after the MDA and before the invoices. Check them, then send. Each batch then goes through an **acknowledgement** and a
**settlement**:

- **rejected lines** — put them on the waiting list (**Put refused services on
  the waiting list**), correct them, and they leave with the next envoi;
- **rejected batch** — a format problem, to escalate;
- **settlement** — check the amount paid against the amount accepted.

The **eFact Cockpit** gathers everything to be done into stacks: to send,
awaiting insurer, to correct, to reconcile, overdue payments.

### One envoi per month, and the waiting list

An insurer accepts **one envoi per month** from a nursing home. There is no
separate remainder or credit-note batch any more: a service that cannot leave
with its month — awaiting an OA agreement or an MDA answer, removed by hand,
refused by the insurer, or a credit note to send — waits in **eHealth → eFact →
To Handle → Services on hold**. Once its cause is dealt with (**Ready for the
next envoi**), the next **Generate eFact** claims it, with its own service
dates. The period's blue banners (**N service(s) held back**, **N service(s)
from an earlier month**…) show what moves between months.

→ [eFact rejections](ehealth/efact-rejets.md) · [Settlements and payments](ehealth/efact-paiements.md)
· [Services on hold (eFact waiting list)](ehealth/efact-attente.md)

### When to send

The former sending deadline — the 20th of the following month — was
**abolished**: a batch is no longer refused for being late. Send as soon as the
month is billed all the same: the insurer's **payment** deadline, and the
late-payment interest it opens, run from the day the batch is sent. See
[Payment tracking and settlement reconciliation](ehealth/efact-paiements.md).

| Step | Done when |
|---|---|
| **MDA** | every resident is at **Success** |
| **Katz** | the **Katz à faire** counter is empty |
| **eFact** | the batches are sent |
| **Follow up** | the **eFact Cockpit** stacks are empty |
| **Waiting list** | nothing is left **To correct** in **Services on hold** |

## Absences and hospitalisations seen by the INAMI

The common page [Absences and hospitalisations](../facturation/absences.md)
explains how to record an absence. In Belgium, two rules apply on top.

**Counting the days.** The INAMI allowance is computed on the **presence days**.
On the day of departure and the day of return, the **time** (Brussels time)
decides whether the day counts, with the thresholds of each type of absence:

| Day | Counts as a present day when the resident… |
|---|---|
| Day of departure | leaves at **12:00** or later |
| Day of return | is back before **12:00** — before **14:00** after a **Hospitalization** |

A **Hospitalization** shorter than 24 hours that spans midnight counts as
**one** day of absence. The **dates and times** of departure and return
therefore matter — WideCare relies on them for an exact count.

**Notification to the mutuality.** An absence of **more than 72 hours**, or
**any hospitalisation**, must be reported:

- confirming the absence prepares an **Annexe 11** (departure notification);
- the resident's **return** prepares an **Annexe 7** (readmission).

WideCare prepares these notifications for **every** absence, when you confirm it
and when you record the return: check them, and send those the rule requires.
Deleting an absence entered by mistake also deletes its notifications never
sent. Once one of them has been sent to the mutuality, the absence can no longer
be deleted: the sent notification is the record of the transmission, to settle
with the mutuality; **View eAgreement** opens it.

**The lost-forfait check.** Every day, WideCare looks for absences of more than
72 hours that no agreement covers. Each one gets a to-do **Forfait risk: send
Annexe 11** on the absence, so the departure notification is sent before the
forfait is lost. The to-do is withdrawn once the month is settled, or when the
resident attends a day care centre (no rest-home Annexe 11 is owed then).

→ [Agreements (eAgreement)](ehealth/eagreement.md) · [Collective holidays](ehealth/vacances-collectives.md)

## Departure and death

Closing a stay (see [Departure and death](../facturation/depart-deces.md))
prepares the **Annexe 11** departure notification to the health insurance fund.

The INAMI allowance, unlike the accommodation, is billed on the **month actually
served**: it stops at the end of the INAMI intervention. If a resident leaves or
dies during an already invoiced month, the period's **Corrections pending**
banner flags the over-declared allowance. On the resident side, **Refresh**
raises the corrective document; on the mutuality side, **Prepare the due credit
notes** puts the credit notes on the eFact waiting list, and they leave with the
next ordinary envoi. The [Annexe 12](note-de-frais-annexe12.md)
reflects the actual days of presence.

→ [Agreements (eAgreement)](ehealth/eagreement.md) · [Electronic invoicing (eFact)](ehealth/efact.md)

## Supplements declared to the mutuality

In the supplements catalogue (**Supplements → Configuration → Catalogue**), the
**Pseudo-code** field holds the **declaration pseudo-code** of a supplement,
when it is declared to the insurance body.

Depending on its **category**, a supplement is either **declared** to the
insurance body in the eFact (**ET50** record), or billed **only on the
resident's invoice**. The product category carries the choice in **Declared to
the OA (ET50)** — see [Billing settings](../configuration/reglages-facturation.md).

## The billing dashboard in Belgium

The **Billing → Dashboard** gains two Belgian cards:

- **Rest home** — what to prepare before billing: **MDA to request** (residents
  with a mutuality and nothing asked this month), **Katz to assess** (no
  assessment, or reassessment due), **Agreement requests to send** (drafts not
  sent to the mutuality) and **Admission not agreed by the OA** (not sent,
  awaiting the mutuality, refused, or no request). It also opens the
  [occupancy board](occupation-mr-mrs.md), the MDA requests and batches and the
  eAgreement requests.
- **Insurer billing (eFact)** — the eFact stacks: **To send**, **Awaiting OA**,
  **To correct**, **To reconcile**, **OA payments overdue**, the **Services on
  hold**, the **Blocking checks** before sending, the **Settlements received**
  and what is already **On the bank account**, with the **eFact cockpit**.

Each figure opens the records behind it.

## CODA bank files

The common page [Bank statements](../facturation/releves-bancaires.md) explains
how to import the bank files and reconcile their transactions with the
invoices. In Belgium, a bank journal set to **File import** also reads the
**CODA** files of the Belgian banks (Febelfin standard):

- a file can hold several days and several accounts: each account goes to the
  bank journal that has it;
- the balances of the file are checked against its movements;
- a globalised movement is replaced by its details when they add up to it;
- the Belgian structured communication (+++xxx/xxxx/xxxxx+++) is read: a
  transfer that quotes the one of an open invoice, for its exact amount, is
  reconciled on import.

## The CPAS in split billing

A **CPAS** (Public Centre for Social Welfare) steps in on the **resident's
share** only — accommodation and supplements. The INAMI allowance is never
split: it goes to the mutuality through eFact.

- **The CPAS pays everything** → set the resident's **Billing contact** to the
  CPAS.
- **The CPAS pays part of it** → add the CPAS as a debtor in
  [split billing](../facturation-partagee/index.md), with its percentage, and
  the other payers (resident, family) for the balance.

Recording the decision and routing the invoice are detailed in
[CPAS coverage](cpas.md).

## What's next

- [The INAMI dependency allowance](forfait-inami.md) — Katz → category → billed amount.
- [Electronic invoicing (eFact)](ehealth/efact.md) — generate, send and follow the batches.
- [Insurability (MDA)](ehealth/mda.md) — the check to run at the start of the month.
- [Agreements (eAgreement)](ehealth/eagreement.md) — admission, absence, return, departure.
- [The expense note (Annexe 12)](note-de-frais-annexe12.md) — individual and summary notes.
- [CPAS coverage](cpas.md) — when a CPAS pays for the resident.
- [Occupancy MR / CS / MRS](occupation-mr-mrs.md) — the beds against the approvals.
- [The billing journey](parcours-facturation.md) — from admission to payment.
- [Billing](../facturation/index.md) — the common billing, valid in every country.
- [The billing dashboard](../facturation/tableau-de-bord.md) — the months to bill, the corrections pending and the Belgian counters.
- [Bank statements](../facturation/releves-bancaires.md) — importing the bank files, CODA included, and reconciling them with the invoices.
- [Invoice type: in advance or in arrears](../facturation/type-de-facture.md) — including the type of a single month (yellow row, **Apply the Invoice Type**).
