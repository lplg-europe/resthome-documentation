---
modules: [healthcare_bank_statement, healthcare_bank_statement_accommodation]
sectors: [mr, csj, rs, gp]
---

# Bank statements

:::{rh-description}
Import the bank files (CAMT.053, CSV, Excel) on a bank journal in WideCare and reconcile their transactions with the invoices: proposals, automatic reconciliation of the certain ones, duplicates and undo.
:::

:::{rh-faq}
Which bank files can I import?
: CAMT.053 files, and the CSV or Excel (.xlsx) exports of the bank, one or several at once, also inside a ZIP archive. A file can weigh up to 20 MB.

What happens if I import the same file twice?
: Nothing is imported twice: the transactions already there are counted as **Already imported**. The same movement read from a file in another format is flagged **Possible duplicate**, kept out of the automatic reconciliation, until you say whether it is one.

Which transactions are reconciled on their own?
: The **Certain** ones: their communication carries the structured reference of open documents whose total is the amount. With **Reconcile on import**, they are reconciled as soon as the file is imported.

Does WideCare propose a match on the amount alone?
: Never: the debtors of one resident often owe the same amount on the same day. A proposal needs a reference, a document number, a registered payment or a known payer.

Can I undo a reconciliation?
: Yes. **Undo the reconciliation** makes the documents of the transaction open again.

Why is there no file import on my bank journal?
: **Bank Feeds** must be set to **File import** on the journal. The file import is for databases without the Odoo Accounting app (Enterprise), which brings its own bank screens.
:::

Your bank provides the movements of an account as a file. WideCare imports it
on the bank journal of that account and matches each transaction
with the invoices it pays: the invoices are then paid, and the billing knows
what is really on the bank account. Everything starts from the card of the bank
journal on the **Invoicing → Dashboard**.

Importing and reconciling are open to the invoicing users; switching the file
import on, on the journal, is for the accounting administrator.

:::{note}
The file import is for databases without the Odoo Accounting app (Enterprise):
with it, the bank journals use that app's own import and reconciliation
screens, and the screens of this page do not show.
:::

## Switching the file import on

Once per bank journal:

1. Open **Invoicing → Configuration → Accounting → Journals**, then the bank
   journal of the account.
2. On the **Journal Entries** tab, set **Bank Feeds** to **File import**.
3. Leave **Reconcile on import** ticked: a transaction that carries the
   structured reference of an open invoice, for its exact amount, is reconciled
   at import.

Fill in the journal's **Bank Account Number**: a file about another account goes
to the journal that has it, or is refused. A journal without a number takes the
account of the first file imported, for the accounting administrator only,
since the number prints on the invoices.

As long as **Bank Feeds** is not **File import**, the journal shows none of the
screens below.

## Importing a bank file

Three ways, with the same result:

- on the **Invoicing → Dashboard**, the **Import** button of the bank journal's
  card, or the files dropped on the card;
- the **Import bank files** button on the journal;
- **Import** at the top of the **Bank transactions** list.

Choose one or several files — **CAMT.053**, **CSV** or **Excel** (.xlsx) — or a
ZIP archive that holds them. Each file becomes an imported file, listed under
**Imported files** in the menu of the card, with its status:

| Status | What it means |
|---|---|
| **Imported** | Its transactions are in. The file counts the **Transactions imported**, those **Reconciled on import**, those **Already imported** and the rows **Left out**, refused or not yet booked by the bank. |
| **Columns to confirm** | A CSV or Excel file whose columns were not recognised. Say what each column **Holds**, check the **Header row** and the **Order of the dates**, then click **Import**. The layout is remembered on the journal for the next files. |
| **Refused** | The file could not be read: the message says why. Once the cause is dealt with, click **Try again**. A refused file never holds the others back. |
| **Removed** | Its transactions were taken back. **Import again** brings them back. |

## Reconciling the transactions

The **Transactions** button of the card opens the **Bank transactions** of the
journal, filtered on **To reconcile**; the card also counts the transactions
**To reconcile**. For each transaction, WideCare proposes the open documents it
pays, with a **Match** level:

| Match | When |
|---|---|
| **Certain** | Every structured reference of the communication is an open document, and their total is the amount. |
| **Likely** | A structured reference with another amount, a document number, a payment registered on this journal, a known payer with one document of that amount, or the payer's name with the amount. |
| **Possible** | Several candidates, or the only combination of documents that adds up to the amount. |

A payment registered on another journal (the cash box, for instance) is never
proposed, but you can pick it by hand.

![The bank transactions: the document proposed for each amount and how certain the match is, the buttons for the ticked lines, and Reconcile at the end of the line](../assets/screenshots/facturation/releves-bancaires-liste.webp)

Select transactions in the list, then:

- **Reconcile the certain ones** reconciles their **Certain** proposals;
- **Validate the proposals** reconciles the **Certain** and **Likely** ones, and
  leaves the **Possible** ones and the possible duplicates for you to look at;
- **Undo the reconciliation** makes their documents open again.

On a row, **Validate** accepts its proposal, and **Reconcile** opens the
reconciliation window.

Once reconciled, the invoice is paid: on the [billing
dashboard](tableau-de-bord.md), its amount moves to **On the bank account**.
WideCare also remembers the payer's account on the partner, for the next
transfers.

### The reconciliation window

**Reconcile**, or a click on a transaction, opens its window: the date, the
**Other party**, its **Account**, the **Communication** and the amount, the
**Partner** it pays for, and a **Search** on the number, reference, partner,
resident or amount of a document.

- On **Open documents**, tick the documents the transaction pays. For an
  invoice of a stay, the **Resident** column shows who it concerns, even when a
  relative pays it.
- On **Other accounts**, book a part on another account: bank fees, for
  instance.
- **Remaining** shows what is not allocated yet. **What to do with the rest**:
  **Leave it to reconcile**, or **Keep it on the partner's account**.

**Reconcile and next** reconciles and opens the next transaction, **Reconcile**
stays on this one, **Undo the reconciliation** opens its documents again and
**Accounting lines** shows the entry.

![The reconciliation window: the partner and the search field, the open documents to tick, the rest still to allocate, and the Reconcile and next button](../assets/screenshots/facturation/releves-bancaires-reconcilier.webp)

### Duplicates

The same movement can come twice, in two files of different formats (a
CAMT.053 and a CSV export of the same days, for instance). WideCare then flags
the second one **Possible duplicate** and never reconciles it on its own. Open
it: **It is a duplicate: remove this one** keeps the transaction already there,
**It is not a duplicate** keeps both. The **Possible duplicates** filter lists
them.

## Taking an import back

On an imported file, **Remove the transactions** takes its transactions and
statements back, as long as none of them is reconciled: undo the
reconciliations first. **Import again** brings them back, and **Download** gives
the original file.

:::{admonition} In Belgium
:class: rh-country rh-country-be

The bank journals also import the **CODA** files of the Belgian banks, and
recognise the Belgian structured communication (+++xxx/xxxx/xxxxx+++): see
[Billing a month in Belgium](../belgique/facturation.md).
:::

## Further reading

- [The billing dashboard](tableau-de-bord.md) — from the invoice to the bank account.
- [Billing a month, step by step](facturer-un-mois.md)
- [Accounting bridge](pont-comptable.md)
- [Billing](index.md)
