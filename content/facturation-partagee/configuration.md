---
modules: [healthcare_split_billing]
sectors: [mr, rs]
---

# Setting up a split

:::{rh-description}
Setting up split billing in WideCare: the accounting settings, the debtors on the resident's contact and their participation dates, capture at admission, and what happens when the debtors change.
:::

:::{rh-faq}
Where do I set the debtors?
: On the resident's contact (the Contact link under their name): choose a split Invoice Type at the top, then fill in the Split Billing Partners list in the Invoicing tab. The same list can be edited from the stay.

What must be configured before the first split invoice?
: A dedicated split billing journal and a suspense account, in the billing settings, Optional features block. Without them, generation stops before anything is produced.

I changed the debtors. Which months does it affect?
: The running stay follows the new debtors from the next generation of a month not invoiced yet. A stay that has ended keeps the debtors it was billed with.

Can the debtors differ for one month only?
: Yes. In the resident's detail of a billing period, Debtors (this period) picks among the resident's debtors for that month alone.

How do I take a debtor out of the split?
: Give their line a Participation End. Do not delete it: a debtor already invoiced cannot be deleted, because their line says which months they paid.

Which debtors share a month?
: Those taking part on the first day of the month whose room is billed: the next month for a resident billed in advance, the month itself in arrears.
:::

## 1. The accounting settings

In the [billing settings](../configuration/reglages-facturation.md), block
**Optional features**:

1. Tick **Split Billing (food debtors)**. The split billing feature is
   installed.
2. Fill in **Split Billing Journal** — a journal of its own, separate from the
   resident journal.
3. Fill in **Split Billing Suspense Account** — the account that carries the
   resident statement. It must be a **balance sheet** account (499xxx), never
   an income account.

:::{admonition} Required before generating
:class: warning

Without these two settings, the generation of split invoices stops **before**
touching anything. Nothing is produced, nothing is deleted. The generation
also stops when the suspense account is not a balance sheet account, and says
which account to replace.
:::

The **Split Billing Journal** must differ from the **Resident Journal**: saving
the settings with the same journal in both is refused. Only the resident
statement goes in the split billing journal; the debtors' invoices stay in the
resident journal.

## 2. The debtors on the resident

1. Open the resident's contact: the **Contact** link under their name.
2. At the top of the form, set **Invoice Type** to **Split Billing —
   Anticipatory** or **Split Billing — Arrears**, depending on whether the
   month is billed in advance or in arrears. See
   [Invoice type](../facturation/type-de-facture.md).
3. In the **Invoicing** tab, fill in the **Split Billing Partners** list: the
   **Debtor**, the **Intervention Type** (**Percentage**, **Fixed amount** or
   **Variable**), and the **Invoice %** or the **Fixed Amount**.
   **Participation Start** and **Participation End** stay empty for a debtor
   who takes part from the start and until further notice.
4. Save.

While the percentages do not reach 100, a red **Remaining to allocate** line
shows what is left. The order of the lines matters: the **last** line absorbs
the rounding.

With fixed amounts, they are invoiced first and the **Variable** debtor takes
what is left. When the resident's share is smaller than the fixed amounts, each
is invoiced pro rata and the variable debtor gets nothing.

![The Split Billing Partners list on the resident's contact: one line per debtor with its Invoice % and empty participation dates](../assets/screenshots/facturation/partage-debiteurs-contact.webp)

:::{admonition} Percentages balance themselves
:class: tip

On saving, lines left at zero share what remains; otherwise the last untouched
line absorbs the difference. Deleting the line of a debtor never invoiced frees
their share to the last one. Fixed amounts are never rebalanced automatically.
:::

A few rules worth knowing:

- a resident cannot be their own debtor;
- a debtor appears only once on the same days: the same debtor can come back
  on a later line, once the earlier line has a **Participation End**;
- a debtor already invoiced for the resident **cannot be deleted**: set a
  **Participation End** instead (see below);
- with dates, the shares must add up on every stretch of days: the message
  names the day from which they no longer add up;
- a fixed amount must be positive;
- **an archived debtor blocks generation**, naming the person concerned;
- a resident set to split billing **without any debtor** is refused.

## 3. At admission

The [admission wizard](../admissions/admettre.md) carries the same list: the
debtors can be recorded straight away. If the resident already has some, the
wizard shows them for reference only, with a note saying to change them on the
resident's record rather than in the dialog.

## 4. When the debtors or the type change

- **A running stay follows the resident's debtors.** A debtor added, changed
  or given an end date applies from the next generation of a month not
  invoiced yet. Draft documents are rebuilt; a posted document never changes.
  The stay form shows the same **Split Billing Partners** list and lets you
  edit it: the change is written to the resident.
- **Which debtors share a month.** A month is shared between the debtors
  taking part on the **first day of the month whose room it bills**. For a
  resident billed in advance, the October period bills November's room: the
  debtors taking part on 1 November share it. In arrears, the October period
  is shared by the debtors taking part on 1 October. The admission invoice
  follows the debtors of its first day billed.
- **An ended stay keeps its debtors.** Its **Split Billing Partners as Billed**
  stay as they were, so a month regenerated later is split as it was billed.
- **For one month only**, open the resident's detail in the billing period:
  **Debtors (this period)** picks among the resident's debtors, the stay's by
  default, and checks that the shares still add up.
- **Changing the invoice type** (to or from split billing, or in advance ↔ in
  arrears) applies from today to the running stay. See
  [Invoice type](../facturation/type-de-facture.md).

## 5. Take a debtor out of the split

A debtor who stops paying keeps their line: it says which months they paid,
and so who gets the money back if a month is later given back.

1. Open the resident's contact, **Invoicing** tab, **Split Billing Partners**
   list.
2. On the debtor's line, fill in **Participation End**: their last day.
3. Save.

![Filling in the Participation End of the debtor who stops paying, on their line of the Split Billing Partners list](../assets/screenshots/facturation/partage-retirer-debiteur.webp)

With percentages, the other debtors take over the freed share from the next
day. A line that also covers earlier days keeps its share for them: it ends on
the same day, and a copy of it takes the new share from the next day. For
example, with a son and a daughter at 50 % each, a **Participation End** on
30 November for the daughter gives:

| Debtor | Invoice % | Participation Start | Participation End |
|---|---|---|---|
| Son | 50 | | 30/11 |
| Daughter | 50 | | 30/11 |
| Son | 100 | 01/12 | |

![After saving: both lines end on 30 November and a copy of the remaining debtor's line takes 100 % from 1 December](../assets/screenshots/facturation/partage-debiteur-retire.webp)

With fixed amounts, nothing is rebalanced: adjust the shares yourself, with
dates, so that each stretch of days still has its variable debtor.

:::{admonition} Debtor taken out by mistake
:class: tip

Delete the line the end date added (**Son 100 % from 01/12** in the example)
and clear the two **Participation End** dates, in the same save. The added
line can be deleted as long as no invoice of that debtor for those months is
posted.
:::

A new debtor who joins later gets a line with a **Participation Start**.

## What's next

- [The documents produced](factures.md)
- [Invoice type](../facturation/type-de-facture.md)
- [Billing settings](../configuration/reglages-facturation.md)
- [Invoicing a month, step by step](../facturation/facturer-un-mois.md)
