---
modules: [l10n_health_be_efact, l10n_health_be_perdiem_ehealth]
howto_auto: true
sectors: [mr, csj]
---

# Correcting a sending after it has left

:::{rh-description}
How to correct an eFact sending the insurer has already received: credit notes for what was over-billed, and corrections to re-bill a refused line, both carried by the next ordinary sending.
:::

:::{rh-faq}
How do I cancel an allowance already billed to the insurer?
: Click Create Credit Note on the sending concerned. The services go to the eFact waiting list, marked "To correct", and the next sending to that insurer carries the credit note, which references the original invoice. You never simply put a negative line in next month's file.

Do I have to wait for the settlement before crediting?
: No. Create Credit Note is offered as soon as the sending has left (Sent (platform)), and up to Settled and Closed. Only a Rejected sending cannot be credited: nothing was claimed, so it is retransmitted instead.

Can I credit only one service instead of the whole invoice?
: Yes. The credit-note assistant lists every service of the sending, all ticked by default. Untick the correct ones. You can also select the services in eFact Lines and credit them from there, across several months and insurers.

A line was refused but the amount was simply wrong — do I resend everything?
: No. Use "Correct & re-bill" on the refused line, enter the right amount and click Record the correction. The next sending to that insurer claims the line again, referencing the refused invoice.

What is the difference between a credit note and a correction of a refused line?
: A credit note **takes back** something the insurer accepted. A correction **re-introduces** something the insurer refused, after you fixed the cause. Opposite directions, different regulatory codes.
:::

A sending that has left is history: you never edit it. Two instruments exist to
correct it afterwards, and picking the right one matters — the insurer reads them
differently.

| Instrument | Use it when | Direction |
|---|---|---|
| **Credit note** | The insurer **accepted** something that should not have been billed. | Takes money back |
| **Correction of a refused line** | The insurer **refused** a line, and you have fixed the cause. | Re-bills what was refused |

:::{admonition} One sending per month and per insurer
:class: note

An insurer accepts **one** sending per month. There is no separate credit-note
file and no separate remainder file any more: credit notes and corrections wait on
the eFact waiting list, **Services on hold**, and leave inside the **next ordinary
sending** to the insurer concerned. See [Electronic invoicing (eFact)](efact.md)
for the waiting list itself.
:::

## Credit note — taking back what was over-billed

Typical cases: a resident died or left mid-month and the allowance was billed to
the end; a category was billed higher than the one finally agreed.

### From the sending

On the sending, click **Create Credit Note**. The button is offered from **Sent
(platform)** onwards: **Transmitted (OA)**, **Acknowledged (OA)**, **Partial
Reject**, **Reliquat created**, **Settled** and **Closed**. The insurer holds the
claim as soon as the file leaves, so there is no need to wait for the settlement.

The assistant lists the services of the sending, **all ticked by default**:

- leave everything ticked to credit the **whole** invoice;
- untick the correct services to credit **only** the incorrect ones.

Refused services are not listed — the insurer never accepted them, so there is
nothing to take back (see the correction below). Services already credited are
not listed either.

**Re-invoice the credited services** is ticked by default: right behind the
credit note, the same services are claimed again, and you adjust their amounts on
the waiting list before the sending leaves. Untick it only when the service should
not be billed at all.

Click **Put on the waiting list to credit**. The services go back on the eFact
waiting list, marked **To correct**. The next sending to their insurer carries the
pair: first the credit note, which annuls what the insurer accepted and
**references the original invoice**, then the corrected re-invoice.

![Create Credit Note window listing the services of the sending, with Re-invoice the credited services and Put on the waiting list to credit](../../assets/screenshots/efact/correction-note-credit.webp)


### From the eFact lines

When three services out of forty are wrong, start from the lines instead. In
**eHealth → eFact → Batches and Settlements → eFact Lines**, select the services,
then **Actions → Create Credit Note**. The selection can cover **several months
and several insurers**: WideCare warns you when it spans several insurers, and each
service waits for the next sending to its own insurer — as many files as there are
insurers, nothing to split by hand.

:::{admonition} Never a negative line in next month's file
:class: warning

A credit note travels **inside** the next monthly sending, but as its **own
credit-note invoice** that names the invoice it corrects. A plain negative line
slipped into the month's billing carries no such reference and does not comply
with the INAMI instructions — the insurer cannot tell what is being taken back.
Always go through **Create Credit Note**.
:::

:::{admonition} The sending total must stay above zero
:class: note

The insurer refuses a sending whose total is zero or negative. A credit note
therefore never leaves alone: it rides with the month's ordinary invoices, whose
positive amounts keep the file above zero.
:::

## Correcting a line the insurer refused

When a settlement refuses part of a sending, the rest is paid and only the
refused lines need attention. On a refused line, the pencil **Correct & re-bill**
(eHealth managers) opens the **Correct & re-invoice** assistant, showing:

- the amount **originally billed**;
- the insurer's **rejection** — code and reason, as returned;
- the corrected **Start date**, **End date** and day count;
- the **Corrected amount** to claim, pre-filled with the original.

Enter the right values, add a short note on what you corrected, and click
**Record the correction**.

![Correct and re-invoice window with the amount originally billed, the insurer's rejection, the corrected dates and amount, and Record the correction](../../assets/screenshots/efact/correction-ligne-refusee.webp)


WideCare then:

- **leaves the original line rejected** — that is the insurer's own answer and it
  must not be rewritten;
- claims the corrected amount again as a **reintroduction** referencing the
  refused invoice: inside the **next sending to this insurer** when a line was
  refused, or inside the **resend** when the whole file was refused.

There is no separate remainder sending to generate: the next ordinary sending
carries the correction, and its [pre-send checks](efact-controles.md) apply as usual.

:::{admonition} Correct the cause first, the amount second
:class: important

Re-billing the same line with a different amount does not fix a rejection whose
cause was insurability, dates or category. Read the reject reason: if it points
at the resident's file, fix that first — otherwise the correction comes back
refused too.
:::

## Further reading

- [Rejections and how to fix them](efact-rejets.md) — reading a settlement, reject codes.
- [Settlements and payments](efact-paiements.md) — what the insurer actually paid.
- [Services on hold (eFact waiting list)](efact-attente.md) — what leaves with the next envoi.
- [Electronic invoicing (eFact)](efact.md) — the full cycle.
- [Departure and death](../../facturation/depart-deces.md) — the most common cause of an over-billed allowance.
