---
modules: [l10n_health_be_efact, l10n_health_be_perdiem_ehealth]
sectors: [mr, csj]
---

# eFact rejections — causes and solutions

:::{rh-description}
Why a nursing home eFact invoice is rejected by the mutuality and how to fix it in WideCare: insurability, allowance, dates, duplicate, resend.
:::

:::{rh-faq}
Why is an eFact invoice rejected?
: Most often: invalid insurability (MDA), the wrong mutuality on the record, an allowance declared beyond the end of the INAMI intervention, an unclosed absence, a missing Katz category, an incorrect NISS or a duplicate sending. The rejection code and reason returned by the insurance organisation indicate the cause.

What should you do when an eFact batch is rejected?
: You do not resend a batch as-is: you fix the cause at the source (MDA, mutuality, Katz, dates…), then retransmit. A batch can be retransmitted only once, and its resends are listed under Follow-ups to avoid duplicates.

What is the difference between a global rejection and a partial rejection?
: A partial rejection refuses only some lines (the rest is paid): the refused services go back on the eFact waiting list and leave again with the next sending to that insurer. A global rejection refuses the whole batch: you fix the cause and retransmit it.

How do I correct an over-invoicing (departure, death, over-declared allowance)?
: The self-check flags it. Correct the resident side, and if the mutuality share is affected, click Create Credit Note on the sending concerned: the services go on the eFact waiting list and the credit note leaves inside the next sending to that insurer.
:::

When you send the [eFact](efact.md), the **insurance organisation (OA)** checks
each line and returns a result to you. This page explains **how to read a
response**, **why a batch or a line is rejected**, and **how to fix it, then
resend**.

:::{admonition} Two lines of defence
:class: info

Most rejection causes are **intercepted by WideCare before sending** (period
self-check, checks at generation). They then appear as an **anomaly message**
to handle, not as a rejection. The cases that slip through anyway then come
back as an **OA rejection**. This page covers both.
:::

## The response cycle, in plain terms

After a batch is sent, the OA's responses advance the **batch status** and fill
in the **amounts** (invoiced / accepted / refused):

1. **Acknowledgement of receipt** — the OA confirms having received the file
   and passed the first check. Nothing to do.
2. **OA settlement** — the OA returns the result **line by line**: what is
   **accepted** and what is **refused**. WideCare reconciles this settlement and
   updates the batch amounts.
3. **Acceptance and/or rejection** — three possible outcomes:
    - **everything is accepted** → the batch is settled, then can be closed;
    - **partial rejection** — some lines are refused, the rest is paid: the
      refused services go back on the eFact **waiting list**, and the next
      sending to that insurer claims them again;
    - **global rejection** — the whole batch is refused, nothing is paid: you
      fix the cause and **retransmit** it.

:::{admonition} When is a batch rejected globally?
:class: note

The insurance organisation rejects the **whole batch** (920099) in case of a
**blocking error** or when the **error rate exceeds about 5%** of the lines.
Below that, the faulty lines are subject to a **partial rejection** and the
rest is paid — which is why it pays to handle the self-check and the MDA
**before** sending.
:::

## Reading a list where batches have been resent

A rejected batch is never modified in place: fixing it produces a **resend**, a
new batch that takes over. Over a month, one invoice can therefore be carried by
a **chain** of batches. The list is built to show you the **thread**, not the
paperwork.

- The status you see on a row is the status of the **whole thread** — the last
  resend in the chain. A batch that was rejected, resent and then paid reads
  **Settled**, because that is where the invoice actually stands.
- The **Current batch** column names the live batch of the thread.
- The **Resend** column says what became of the refusal: **To resend**,
  **Resend to be sent** (the resend is ready but has not left yet), **Resent**
  or **Waived**.
- Opening a rejected head lands you on a banner — **Resend already created** —
  with an **Open the live resend** button. Its own status below is historical:
  the corrections belong on the live resend, not here.

:::{admonition} "My batches have disappeared"
:class: tip

The list opens on the **Active threads** filter, which folds away the threads
already superseded — globally rejected then re-submitted, or waived — when a
fresh submission covers the same insurer for the same month. One live row per
insurer, instead of a pile of dead ends.

Nothing is deleted. Switch to the **Superseded / waived** filter to see them. The
list groups each thread under its original batch and shows every resend right
below it; on a batch, the **Follow-ups** button opens its resends and corrections.
:::

![Batch rejected as a whole with its Follow-ups button, which opens its resends and corrections](../../assets/screenshots/efact/rejet-suivis.webp)


To see what was refused, click the batch's **Lines** button and filter on
**Rejected**. On each refused line, the **Rejected Amount** says what the OA
does not pay, and the **Rejection Code** with its **Rejection Reason** in plain
language point to the cause. To look a code up, open **eHealth → Configuration
→ eFact Tools → eFact Reject Codes** (eHealth managers).

![Batch lines filtered on Rejected, with the rejected amount, the rejection code and the rejection reason of each line](../../assets/screenshots/ehealth/13-efact-lignes-rejetees.webp)

## Frequent rejection causes → action

| Cause | What you see | Action in WideCare |
|---|---|---|
| **Invalid or missing insurability (MDA)** | The **MDA** counter is not green; batch held back at sending; or an OA rejection for insurability | Run **Check MDA**, get the **Success** status for each resident, then **regenerate** the eFact. The MDA must be validated **before** generating the eFact. |
| **Wrong or missing mutuality** | The allowance goes to the wrong OA (rejection) or does not appear in the batch | Enter/correct the **mutuality** on the resident's record, then **regenerate**. Check that each resident invoiced under third-party payment does have a mutuality. |
| **Allowance declared beyond the end of the intervention** | Self-check: **"Over-declared OA allowance"**; the OA refuses the extra days | Issue a **credit note** for the over-declared days if they were accepted, or **correct** the refused line (see [Correcting a sending](efact-corrections.md)). |
| **Room freed / death — accommodation still invoiced** | Self-check: **over-invoicing**; refusal of the undue days | **Close the accommodation** on the correct date + **credit note**. |
| **Unclosed absence** | The **Absences** counter is active; allowance days are distorted | Close the period's absences, then re-check. |
| **Missing Katz category** | The **Katz à faire** counter; the resident's row shows **No Katz** and gets no allowance | Complete and validate the **Katz evaluation**, then **regenerate**. An older validated evaluation stays valid for billing. |
| **Missing or incorrect NISS** | Mandatory identification data → technical rejection | Correct the **NISS** on the resident's record, then regenerate. |
| **Duplicate sending** | The OA reports an **already received sending** | Do not resend an **already accepted** batch. An insurer accepts **one sending per month**: corrections leave inside the next ordinary sending. |
| **Amount / rate mismatch** | The OA returns an **unexpected amount/rate** | Check the applied **rate** and the line amount, correct the configuration, regenerate, resend. |
| **Technical / format rejection** | **Global rejection**: the file did not pass the format check | Rare case to escalate: use **Contact OA** or **Helpdesk**, fix, then **retransmit**. |

## Partial rejection: back to the waiting list

When the settlement refuses only some lines, there is **no second file**: an
insurer accepts one sending per month. WideCare puts the refused services back on
the eFact waiting list, **Services on hold**, as soon as the settlement arrives.
Correct each one there — the pencil **Correct & re-bill** on a refused line lets
you change its amount or dates, see [Correcting a sending](efact-corrections.md) —
and the next sending to that insurer claims them again, referencing the refused
invoice. The waiting list itself is described in [Electronic invoicing
(eFact)](efact.md).

On the batch, **Put refused services on the waiting list** confirms the hand-over
and closes the batch.

![Partially rejected batch with the Put refused services on the waiting list button and the total rejected](../../assets/screenshots/efact/rejet-partiel-liste-attente.webp)


## Global rejection: retransmit, release or waive

A batch refused as a whole leaves you with three paths, and WideCare tracks them.

![Batch rejected as a whole with the Retransmit, Waive and Release the services buttons and the 920099 response](../../assets/screenshots/efact/rejet-global-trois-chemins.webp)


### Retransmit

**Retransmit** builds a **new batch** from the rejected one. It keeps the refused
sending's **mailing number**: the insurer registered nothing, so this is the same
sending posted again.

- Each line is re-routed to the health insurance fund the resident **actually**
  belongs to today — which is often what the rejection was about. If the lines now
  belong to **several funds**, WideCare creates **one batch per fund**.
- The new batch **re-reads the rate grid**: an allowance whose rate was corrected
  since the generation goes out at the current rate, and the batch's thread names
  each resident whose price moved. A credit note and its re-invoice keep their
  price.
- A batch can only be retransmitted **once**: if a resend already exists,
  WideCare points you to it rather than creating a duplicate.

When a **settlement** refused every line of the batch, the button reads **Create
reliquat**: it re-introduces the refused lines towards the same insurer,
referencing the refused sending.

:::{admonition} Retransmit re-sends the content of the batch
:class: warning

If the billing was **corrected** since the batch was sent — a stay closed, a
death capped, lines regenerated — retransmitting would re-send the amounts from
*before* the correction. WideCare detects it and offers **Regenerate now**, which
rebuilds the batch from the current billing.
:::

:::{admonition} Tick "Reject cause resolved" before sending
:class: important

Re-sending unchanged lines to an unchanged insurer reproduces the same rejection
and spends a mailing number. So the pre-send checks of a resend show
**Reintroduction of unresolved rejects** and **block the sending** until you tick
**Reject cause resolved** on the batch — once you have established that the cause
is fixed, on your side or the insurer's. When the rejection was only about the
amount and every refused line now carries a different amount, the check only
informs you.
:::

![Resend blocked by the unresolved-reject check, with its link to the rejected batch and the Reject cause resolved box](../../assets/screenshots/efact/rejet-renvoi-cause-resolue.webp)


### Release the services

On a **Rejected** or **Error** batch with **no accepted amount**, **Release the
services** frees its services: they become billable again and go into a new
sending at the next generation. The batch keeps its file, its mailing number and
its rejection, but stops claiming them and will not be resent.

### Waive

Sometimes the rejection is right and there is nothing to correct. **Waive**
records that decision: the batch **will not be resent**, the fund's rejection
stands, and the batch leaves the "To resend" worklist.

It is **reversible**: a waived batch can be put back on the worklist at any
time. Both the waiver and its cancellation are written to the batch's log, so
the decision stays traceable.

:::{admonition} Waiving is a management decision
:class: note

It is not a way of tidying up the list. Waiving means accepting the loss of the
amount concerned — which is sometimes the right call when the correction would
cost more than it recovers.
:::

## Fix, then resend

The principle: **you do not resend a rejected batch as-is — you fix the cause
at the source, then resend.**

- **Fix → resend loop.** After handling the cause (MDA, mutuality, Katz,
  absence, dates…), retransmit a global rejection, or let the waiting list carry
  the refused services of a partial one. **Follow-ups** on the batch lists its
  resends, so the same batch is never sent twice.
- **Credit note.** Whenever you have **invoiced more than due** — a departure or
  death during an already invoiced month, an over-declared allowance — correct
  the resident side and, if the mutuality share is affected, click **Create Credit
  Note** on the sending concerned. The credit note leaves inside the **next eFact
  sending** to that insurer — see [Correcting a sending](efact-corrections.md).

## The responses you may come across

Depending on the message returned by the OA, you may see, in the statuses or
the batch log:

| Response | Code | What it means |
|---|---|---|
| **Acknowledgement of receipt** | 931000 | The OA has **received** the file and it passed the first check. Normal step. |
| **Notification with warnings** | 920098 | The batch is **accepted**, but with **warnings** (minor errors) to read. |
| **Settlement** | 920900 | The **line-by-line result**: **accepted** and **refused** amounts. This is where the partial rejections to fix appear. |
| **Global rejection** | 920099 | The **whole batch is refused** (too many errors). Fix the cause and **retransmit**. |
| **Technical rejection** | 920999 | The file did not pass the **format check**; retransmission required after correction. |

## Key points

- **Prevent rather than cure**: handle the **self-check** messages and run
  **Check MDA** before **Generate eFact** — this way, most rejections are
  avoided.
- A **partial rejection** is fixed **line by line** on the waiting list; a
  **global rejection** is **retransmitted**, under the same mailing number.
- An **over-invoicing** (departure, death, over-declared allowance) is corrected
  with a **credit note**, not with a simple resend.

## Further reading

- [Electronic invoicing (eFact)](efact.md)
- [Correcting a sending after it has left](efact-corrections.md)
- [Insurability (MDA)](mda.md) · [MDA errors](mda-erreurs.md)
- [Departure and death](../../facturation/depart-deces.md)
- [FAQ](../../faq.md) · [Glossary](../../glossaire.md)
