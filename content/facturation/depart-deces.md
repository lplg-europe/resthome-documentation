---
modules: [healthcare_accommodation_billing, healthcare_accommodation]
sectors: [mr, csj]
---

# Departure and death

:::{rh-description}
Close a stay (departure or death) in WideCare — billing stops on the correct date and the accommodation billed in advance is given back.
:::

:::{rh-faq}
How do I close a stay on departure or death?
: Open the resident's stay and click End Stay. Enter the End Date & Time and the Departure Reason (deceased, external transfer, return to family or home…), then confirm with End Stay.

Does WideCare give back the accommodation billed in advance?
: Yes. For a resident billed in advance, the days after the departure are given back on a Prepaid Accommodation Refund line of the departure month's invoice, or on credit notes right away if the home chose so.

Why is there a refund when a resident leaves?
: Because accommodation is billed the previous month (anticipatory billing). The care allowance and the supplements, by contrast, are billed on the month actually served.

Is a hospitalisation an end of stay?
: No. The bed is kept and the resident comes back: record an absence instead.

Can I reopen a stay closed by mistake?
: Yes, with Undo end of stay (reopen) on the ended stay. Billing resumes; a month already posted is corrected with a supplementary invoice or a credit note.
:::

When a resident leaves the facility or passes away, all you need to do is
**close their stay**: WideCare stops billing on the correct date and prepares
the **adjustment** for what was billed in advance.

## Close the stay

1. Open the resident's record → their **stay**.
2. Click **End Stay**.
3. Enter the **End Date & Time** and the **Departure Reason** (**Deceased**,
   **External transfer**, **Return to family / home**, **Other**), with
   optional notes.
4. Click **End Stay** to confirm.

:::{admonition} A hospitalisation is not a departure
:class: warning

The bed is kept and the resident returns: record an
[absence](absences.md), not an end of stay. The window reminds you of it.
:::

## What WideCare does automatically

- **Billing stops** on the correct date: nothing is billed after the departure.
- **Accommodation billed in advance given back**: for a resident billed **one
  month in advance**, the days after the departure are given back (see below).
- **Supplements**: recurring supplements are not billed after the departure
  date either. The resident
  stays in the [Supplements app](application-supplements.md) until the month
  they left is invoiced, so the last one-time supplements can still be entered.

:::{admonition} In Belgium
:class: rh-country rh-country-be

The closure also prepares the Annexe 11 departure notification to the
mutuality, and the INAMI allowance stops at the end of the INAMI intervention.
The first **End Stay** can then leave the room billed until it is freed: a
second click, **Close Stay (stop billing)**, closes it. See
[Billing a month in Belgium](../belgique/facturation.md) and
[Agreements (eAgreement)](../belgique/ehealth/eagreement.md).
:::

:::{admonition} Anticipatory billing, in plain terms
:class: note

One month of accommodation is billed **the previous month**. That is why a
departure partway through a month gives rise to a **refund**: it had been
billed in advance, and it is given back upon departure. The care
allowance and the supplements, however, are billed on the month actually
served. See [Invoice type: in advance or in arrears](type-de-facture.md).
:::

## The accommodation billed in advance

The setting **Accommodation billed ahead, at departure** (Settings → Billing)
chooses how the days already billed after the departure come
back:

- **On the monthly invoice** (default): nothing is created at the departure.
  The departure month shows a **Prepaid Accommodation Refund** line in the
  resident's details (quantity = the days, at minus the daily price billed),
  next to the month's supplements. One document for the month: if it falls
  below zero, it becomes a **credit note**.
- **Credit notes right away**: closing the stay creates the credit notes for
  the days given back, one per invoice that billed them.

![Settings, Billing: the Accommodation billed ahead, at departure setting set to On the monthly invoice](../assets/screenshots/facturation/depart-reglage.webp)

The **End Stay** window offers the same choice for one departure only.

![The End Stay window with the departure date and the choice of how the accommodation billed ahead comes back](../assets/screenshots/facturation/depart-fenetre-fin-sejour.webp)

![The resident's details in the departure month: the Prepaid Accommodation Refund line, with the days given back at minus the daily price](../assets/screenshots/facturation/depart-ligne-remboursement.webp)

:::{admonition} When the month can no longer take the refund
:class: note

If the departure month is already closed, or the resident's invoice for that
month is already posted, WideCare switches to **credit notes right away** and
says so in the stay's chatter.
:::

:::{admonition} Departure date moved or cancelled
:class: tip

Move the departure date or click **Undo end of stay (reopen)**: the refund
lines and draft credit notes after the old date are withdrawn, and the next
refresh rebuilds them from the new date. Nothing posted is touched.
:::

## Take back a departure announced by mistake

While the stay is still active, click **Undo end-of-stay declaration**: the
announced date is cleared, and the treatments and the care go on as before.

## Reopen a stay closed by mistake

If you closed a stay in error, click **Undo end of stay (reopen)** on the ended
stay and confirm: the stay becomes active again, the departure is cleared and
billing resumes.

:::{admonition} If the month is already posted
:class: warning

A posted invoice is never rewritten. The billing period shows **Corrections
pending**: click **Refresh** to create the supplementary invoice or credit
note. Other residents are not affected.
:::

:::{admonition} Split billing
:class: note

When the resident's share is [split between debtors](../facturation-partagee/index.md),
the accommodation given back goes to the debtors, never to the resident: each
gets back in proportion to what they were invoiced for the month, on their own
document. See [The documents produced](../facturation-partagee/factures.md).
:::

:::{admonition} Death before the effective admission
:class: note

When a confirmed stay is closed by a death before the resident was actually
admitted, the room booked is billed up to the death, but neither the care
allowance nor the discounts that go with it. If an admission date is entered
afterwards, the care allowance is billed from that date.
:::

## Further reading

- [Absences and hospitalisations](absences.md)
- [Split billing](../facturation-partagee/index.md)
- [Billing overview](index.md)
