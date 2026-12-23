---
modules: [l10n_health_be_ehealthbox, l10n_health_be_ehealthbox_medication, l10n_health_be_pmi]
sectors: [mr, csj]
---

# The eHealthBox

:::{rh-description}
Read and send secure eHealthBox messages from WideCare: the home's mailbox, writing to a caregiver or an institution, receipts, notifications and who has access.
:::

:::{rh-faq}
What is the eHealthBox?
: The secure mailbox of the eHealth platform. Caregivers and institutions exchange encrypted messages in it, addressed by NIHII or company number. WideCare reads and sends the home's messages without leaving the application.

Who can open the home's eHealthBox in WideCare?
: The users of the eHealthBox group, which the head nurse and the eHealth manager hold by default. The menus that read another box or list every message are reserved to the eHealth managers.

How often does WideCare fetch new messages?
: Every 10 minutes in the background. While the mailbox is open on screen, every minute, and 10 seconds after you send a message. A new message raises a notification in the Odoo bell of every user of the mailbox.

Can I link a message to a resident?
: Yes. When you write a message, pick the **Resident** it concerns; on a message received, **Link to a resident…**. The **eHealthBox** button of the resident's record opens all their messages.

How do I archive or delete an eHealthBox message?
: Select it and click **Archive**, or **Delete** (the **Delete** key works too): it goes to **Archived** or to the **Bin**, and **Restore** puts it back. The platform's copy is removed at the next reading of the box.

How do I know a message was read?
: Open the message in **Sent Messages**: the **Receipts** show when it was delivered, when the recipient listed their box, and when they read it.
:::

The **eHealthBox** is the secure mailbox of the eHealth platform. Doctors,
pharmacies, hospitals and nursing homes send each other encrypted messages
through it, addressed by **NIHII** or company number. WideCare opens the home's
box in a familiar mail screen: you read, answer and write without going to the
eHealth website.

:::{admonition} Before you start
:class: note

- The home's **eHealth certificate** is installed and its connection tested —
  see [eHealth and eFact settings](../reglages-ehealth.md).
- Your user belongs to the **eHealthBox** group: the head nurse and the eHealth
  manager have it by default.
:::

## Opening the mailbox

Open **eHealth → eHealthBox → Mailbox**. The screen has the usual folders:

- **Inbox** — the messages received;
- **Sent Messages** — what the home sent, with its receipts;
- **Drafts** — the messages started and not sent;
- **Archived** — the messages put away, still at hand;
- **Bin** — the messages deleted, restored with one click.

Above the list, the filters **All**, **Unread**, **Important** and **With
attachments**, and a search field: **Search a title, a sender, a resident, a
word…**

WideCare fetches new messages **every 10 minutes** in the background. While the
mailbox is open on screen, it reads the box **every minute**, and **10 seconds**
after you send a message — no need to click **Fetch**. Each new message raises a
notification in the **Odoo bell** of every user of the mailbox, so nobody has to
watch the folder.

![The eHealthBox mailbox: the folders of each box, the messages with their sender and their resident, and the open message](../../assets/screenshots/ehealth/ehealthbox.webp)

A banner warns you when the box is nearly **full**: archive or delete the
messages you no longer need, the platform refuses new ones beyond the limit.

## Reading a message

Click a message to open it. Its attachments open or download from the message.
From an open message you can:

- **Reply** or **Forward** it;
- **Mark Unread** to come back to it later;
- **Pin** it to keep it at the top;
- **Archive** it, or **Delete** it — it goes to the **Bin**;
- **Print** it.

The message shows the **Resident** it concerns, when the sender named one, and
whether it is **Encrypted end to end**. **Link to a resident…** links it to a
resident when the sender named none; **Not about this resident** removes a
wrong link. **Metadata** shows the technical details
the sender attached, when you need them.

## Archive, delete, restore

A message archived or deleted stays in WideCare: **Archived** keeps it at hand,
the **Bin** keeps it until you restore it. Each gesture shows **Undo** for a few
seconds. **Restore**, on a message of these two folders, puts it back where it
was. The copy on the eHealth platform is removed at the next reading of the box.
A draft, never sent, is deleted for good after a confirmation.

## Acting on several messages

Each row of the list has a checkbox, and the box at the top of the list ticks
them all (**Select all**).

- **Shift + click** a checkbox to tick or untick every message up to that one.
- **Ctrl** or **Shift** + **↑ ↓** extends or shrinks the selection from the
  keyboard.

The head of the list then reads **N selected**, with **Archive**, **Delete**
(or **Restore** in **Archived** and the **Bin**), **Mark Read** or **Mark
Unread**, and **Unselect**. The **Delete** key of the keyboard sends the ticked
messages, or the open one, to the **Bin**. Marking messages read also closes the
activities and notifications they raised.

## Writing a message

1. Click **New Message**.
2. Add the recipients: type a box number (NIHII, national number, company number
   or eHealth number), or click **Search the eHealth directory** to look the
   caregiver or the institution up by name. You can add several recipients.
3. Fill in the **Subject** and the text. Your signature, from your
   preferences, is added under the text of a new message, a reply or a
   forward. Attach files with **Attach Files**, or drop them on the message.
4. Pick the **Resident** the message concerns, when it concerns one.
5. Tick **Encrypted** for health data — only the recipients can open it — and
   **Important** for an urgent message. Choose the receipts you want back:
   **Receipt: delivered**, **Receipt: listed**, **Receipt: read**.
6. Click **Send**.

While you write, the message is saved under **Drafts** every 30 seconds:
**Save the Draft** saves it at once.

From a message already sent, **Send a Copy** sends it again as it went, to the
recipients you choose. If a recipient announced an **absence**, the message is
delivered all the same and the **Away** line shows the dates.

A message the platform refuses stays with the reason, and its sender gets an
activity to deal with it. **Correct and Send Again** reopens it as a new
message, filled in, to fix the recipient or the content and send it.

## Receipts

On a sent message, the **Receipts** show, for each recipient, the moments you
asked for: **Delivered to the server**, **Listed** (they opened their box) and
**Read** (they opened the message). They come back with the next reading of the
box; an empty one does not mean the message was lost.

## Simulation mode

While the eHealth connection is in simulation, the mailbox says **Simulation
mode: nothing reaches the platform.** under its folders; on eHealth's test
platform, it says **Acceptance: eHealth's test platform.** Switch to the real
platform in the eHealth settings.

In simulation, nothing arrives by itself. In simulation or acceptance, never in
production, buttons under that line make a message arrive in the box, read as
a real one is, to show the medication flow:

- **Simulate the Receipts** — the messages sent from the box and not read yet
  get their receipts, **Listed** then **Read**, a few minutes after their
  sending; what waits on them follows, such as a pharmacy order then **Seen by
  the Pharmacy**.
- **Simulate a Physician's Prescription** — a physician's box sends a
  resident's prescription as a PDF: it becomes a prescription to read, its
  lines read off the PDF. When a renewal asked from the box waits for its
  answer, the physician answers it instead.
- **Simulate a Pharmacy Stock Statement** — the house's pharmacy sends its
  stock statement, which updates the residents' boxes.
- **Simulate the Pharmacy's Answer** — the pharmacy answers the last order sent
  to it; the answer lands on the order.
- **Simulate a Pharmacy Invoice** — the pharmacy's invoice of the day, made of
  the residents present and their treatments, becomes a pharmacy invoice.

**Simulate a Physician's Prescription** comes with the prescriptions by
eHealthBox, the three pharmacy buttons with the pharmacy link.

## For the eHealth managers

Two more menus help when something looks wrong:

- **Read a Box (Scenarios)** — reads one box by hand, at once: its state, its
  waiting messages and its receipts, as the eHealth acceptance tests ask;
- **All Messages** and **Recorded Exchanges** — every message and every exchange
  with the platform, to trace a problem; **Download the Report** packs the
  exchanges for eHealth.

## Key points to remember

- **eHealth → eHealthBox → Mailbox** opens the home's secure mailbox; the
  **eHealthBox** button of a resident's record opens their messages.
- **Archived** and the **Bin** keep the messages put away; **Restore** puts them
  back.
- New messages arrive every **10 minutes** — every minute while the mailbox is
  open — and ring the Odoo bell.
- Link a message to its **Resident**; tick **Encrypted** for health data.
- The **Receipts** say when a message was delivered, listed and read.

## Going further

- [eHealth](index.md)
- [Health Directory and CoBRHA](annuaire-sante.md)
- [eHealth and eFact settings](../reglages-ehealth.md)
