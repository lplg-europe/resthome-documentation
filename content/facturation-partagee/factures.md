---
modules: [healthcare_split_billing]
sectors: [mr, rs]
---

# The documents produced

:::{rh-description}
What split billing produces in WideCare: a resident statement totalling zero, one invoice per debtor with its own VAT, the debtor PDF, rounding and safeguards.
:::

:::{rh-faq}
Why does the resident's statement total 0.00 €?
: Because it shows the whole month and then deducts each debtor's participation. It is a statement, not a demand for payment.

Does a debtor see what the others pay?
: No. Their PDF repeats the month's detail, without the deduction lines.

Why is a debtor missing an invoice?
: Because their share rounds to zero everywhere. No invoice is produced for an amount of zero.

How do I find the statement from a debtor's invoice?
: The Resident Statement smart button on the debtor's invoice opens it; on the statement, the Deposits smart button lists the debtors' invoices.

How is the accommodation given back at departure shared?
: In proportion to what each debtor was invoiced for the month, whatever the split rule. Each debtor gets their share on their own document.
:::

Generating the invoices of a month produces, for a resident in split billing,
**one statement and one invoice per debtor**.

## The resident's statement

- It is addressed to the **resident**, in the dedicated journal.
- It lists the whole month — accommodation, supplements — **without VAT**, on
  the suspense account.
- A **Down Payments** section then deducts **each debtor's participation**.
- Total: **0.00 €**.

:::{admonition} A statement marked "Paid"
:class: note

A document totalling zero is considered settled: the statement shows as
**Paid**. It is normal, and means nothing about what the debtors have actually
paid.
:::

## The debtors' invoices

Each debtor receives a real invoice, in the usual resident journal:

- a note at the top recalls the month, the resident, the total of the statement
  and **their** share (a percentage, a fixed amount, or the part not covered by
  the others);
- each line of the month is repeated with the wording **Full amount: … — Your
  participation = x %**;
- income accounts and **VAT are normal**, following the **debtor's** fiscal
  position.

The PDF carries a second page, **Resident Invoice**, which repeats the whole
month — without the deduction lines, so nobody reads what the others pay.

The statement and the debtors' invoices are linked: the **Deposits** smart
button on the statement lists the debtors' invoices, and the **Resident
Statement** smart button on each of them leads back.

## In the billing period

The period's **Invoices** tab lists the statement and every debtor's invoice,
with an **Invoiced To** column naming who receives each one. The amounts are
**signed**: a credit note to a debtor counts against the invoices beside it,
and the totals at the bottom add up what is really owed.

## Other documents split the same way

- **The admission invoice** — the first accommodation of a stay, billed at
  admission, produces a statement and one invoice per debtor too.
- **The switch month** — when a resident moves to split billing in advance
  during a stay, the catch-up of the switch month is a statement plus one
  invoice per debtor, labelled as the switch month.
- **A posted admission invoice to adjust** — when the invoice type changes
  after the admission invoice was posted, the adjustment is settled with each
  debtor who was invoiced. When a room change re-prices the admission month
  after posting, the difference is shared between the debtors taking part on
  its first day, an additional invoice or a credit note in draft for each.
  Changing the debtors never adjusts a posted admission invoice. See
  [Invoice type](../facturation/type-de-facture.md).

## Money given back

What a month gives back is shared by **participation**: each debtor gets back
in proportion to what they were invoiced, whatever the split rule
(percentages, fixed amount plus variable, shares changed since).

### The accommodation billed ahead, at departure

How the days after a departure come back depends on the setting described in
[Departure and death](../facturation/depart-deces.md):

- **On the monthly invoice** (default): the **Prepaid Accommodation Refund**
  line goes on the departure month's statement like any other line, and each
  debtor gets their share of it in their document of the month.
- **Credit notes right away**: closing the stay drafts **one credit note per
  debtor**, linked to their invoice. A notification **Credit notes prepared**
  lists them, and the stay's thread says who gets what. Review and post them.

Example: a fixed amount of 1,500.00 € and a variable debtor paying 1,050.00 €
on a month of 2,550.00 €. The resident dies on the 16th: 14 days, 1,190.00 €,
are given back. The fixed debtor gets 700.00 € (58.82 %), the variable debtor
490.00 € (41.18 %). Each credit note line reads **Full amount: … — your share:
x %**, with the debtor's invoice it relates to.

A credit note already made by hand for one debtor is counted for that debtor
only: it never reduces what another debtor gets back.

### Credits of the month

The negative lines of a statement — accommodation given back, a discount, an
absence reduction — are shared by participation on the last statement that
billed the accommodation, never by the fixed amount rule. The charges of the
month keep the split rule. The debtor's document says so in its note:
**Amounts given back: x %, your participation in** the statement concerned.

A debtor taken out of the split (with a **Participation End**) who paid the
month given back still gets their share of these credits, on a credit note of
their own, and nothing of the month's charges.

### A month that only gives back

When the month's total is below zero, the statement becomes a **credit note at
0.00 €**. Its deductions are under a **Debtors' Credit Notes** section, one line
**Credit note — debtor (x %)** per debtor, and each debtor receives a credit
note for their share. On the debtor's PDF, the **Resident Invoice** page shows
the month as it reads: days given back are negative amounts.

![The resident's statement at 0.00 € with its Debtors' Credit Notes section, one credit note line per debtor](../assets/screenshots/facturation/partage-decompte-note-credit.webp)

![A debtor's credit note for their share, with the Amounts given back note and the statement it relates to](../assets/screenshots/facturation/partage-note-credit-debiteur.webp)

## Rounding

An agreed **fixed amount** is invoiced to the cent; what remains falls on the
**variable** debtor. A debtor whose share rounds to zero everywhere receives
**no invoice**.

## Safeguards

- A **posted** deposit blocks regeneration: WideCare names the invoices to reset
  to draft first.
- **Draft** deposits are replaced, never stacked.
- Resetting the period to draft deletes the statement **and** its deposits
  together.

## What's next

- [Setting up a split](configuration.md)
- [Invoice type](../facturation/type-de-facture.md)
- [Invoicing a month, step by step](../facturation/facturer-un-mois.md)
- [Departure and death](../facturation/depart-deces.md)
