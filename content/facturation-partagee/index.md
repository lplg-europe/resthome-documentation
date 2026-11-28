---
modules: [healthcare_split_billing]
sectors: [mr, rs]
---

# Split billing

:::{rh-description}
Split billing in WideCare: the resident's share divided among several debtors, by percentage or by fixed amount, with a neutral resident statement and one invoice per debtor.
:::

:::{rh-faq}
What part of the invoice is split?
: Only the resident's share — accommodation and supplements. The care allowance paid by the health insurer is not split: it goes to the health insurer in full.

Can I mix percentages and fixed amounts?
: Not freely. Either every debtor has a percentage and the total is exactly 100, or some debtors have a fixed amount and exactly one is **Variable** and takes what is left.

Who can be a debtor?
: Anyone: the maintenance debtors (children, relatives), a public welfare body, a notary, an outside payer.
:::

:::{toctree}
:hidden:

configuration
factures
:::

When the **resident's share** must be paid by **several people** — typically the
maintenance debtors — WideCare splits it automatically, and produces one invoice
per debtor.

## The principle

- The **resident's share** (accommodation + supplements) is divided among the
  debtors, according to a key you set on the resident's contact.
- Split billing is an [invoice type](../facturation/type-de-facture.md):
  **Split Billing — Anticipatory** or **Split Billing — Arrears**.
- Each debtor receives **their own invoice**, with their own VAT treatment.
- The resident receives a **statement** of the whole month, which totals
  **0.00 €**: it shows everything, and charges nothing.

:::{admonition} The insurer's share is not concerned
:class: note

The care allowance goes to the health insurer, as usual. Split billing only
touches what the resident owes.
:::

:::{admonition} In Belgium
:class: rh-country rh-country-be

The INAMI allowance goes to the mutuality through eFact and is never split. A
CPAS that pays part of the resident's share is added here as a debtor. See
[Billing a month in Belgium](../belgique/facturation.md) and
[CPAS coverage](../belgique/cpas.md).
:::

:::{admonition} In serviced residences
:class: rh-sector rh-sector-rs

A serviced residence splits the same way: each month of the contract, and the
month of entry invoiced ahead at the move-in, give a statement plus one invoice
per debtor. See [Billing a residence](../residences-services/facturation.md).
:::

## Two ways of splitting

- **By percentage** — every debtor has a share; the total must be **exactly
  100 %**. A message shows what is **left to allocate**.
- **By fixed amount** — one or several debtors owe an agreed amount, and
  **exactly one** debtor is **Variable**: they take what is left.

:::{admonition} When the amounts do not fit
:class: warning

Fixed amounts are invoiced first. If the resident's share is **smaller** than
the sum of the fixed amounts, each of them is invoiced pro rata and the variable
debtor gets nothing.
:::

## What's next

- [Setting up a split](configuration.md) — the settings, the debtors, the
  admission, a debtor who stops paying.
- [The documents produced](factures.md) — the statement, the invoices, the PDF,
  the money given back.
- [Invoice type](../facturation/type-de-facture.md) — changing to or from split
  billing during a stay, or for one month.
- [Billing settings](../configuration/reglages-facturation.md) — turning split
  billing on.
