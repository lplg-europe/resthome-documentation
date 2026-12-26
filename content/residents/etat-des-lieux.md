---
howto_auto: true
modules: [healthcare_inspection, healthcare_inspection_project, healthcare_inspection_helpdesk, serviced_living_inspection]
sectors: [mr, rs]
---

# The condition report (move-in and move-out)

:::{rh-description}
The move-in and move-out condition report of a room in WideCare: each item of equipment rated OK or Not OK with a photo, reusable templates, and a PDF report ready to sign.
:::

:::{rh-faq}
Where do I create a condition report in WideCare?
: In **Nursing Home → Accommodation → Property Inspections**, click **New**. When you select the resident, the room (from their current stay) and the representative are filled in.

What is the difference between a move-in and a move-out condition report?
: The **Inspection Type** field: **Arrival** records the state of the room when the resident moves in, **Exit** when they leave. The PDF report shows the matching badge.

Can I reuse a standard list of equipment?
: Yes, through **Inspection Templates** (Nursing Home → Configuration → Property Inspections). A template fills in the lines, the sections and the general observations, like a quotation template.

Can a finished condition report still be changed?
: Not directly. Once **Done**, it is locked and cannot be deleted: click **Reset to To do** to reopen it — the reopening is recorded in its history.

How do I sign the condition report?
: In the WideCare app, the representative and the house sign on the screen. Otherwise, print it with **Print → État des lieux** and sign both copies by hand.
:::

The **condition report** records the **state of a room** and its equipment at a
given moment: when the resident **moves in**, then when they **move out**. It is
a **joint assessment**, signed by the resident's representative and by the
house.

Menu: **Nursing Home → Accommodation → Property Inspections**.

:::{admonition} In serviced residences
:class: rh-sector rh-sector-rs

The condition report belongs to the contract: one entry report per unit, even
for a couple, asked at the latest at the move-in. The exit report is asked when
the last occupant leaves. An owner living in their own unit has none.
:::

The **Accommodation** menu is shown to administrative staff, managers,
cleaning staff and maintenance staff.

Each report links a **resident**, a **room** and a **representative**, lists the
**equipment** assessed (OK or Not OK), and produces a **PDF report** on your
letterhead.

```mermaid
graph LR
  A[To do] --> B[Planned]
  B --> C[Done]
  A --> C
```

:::{admonition} An optional module
:class: info

Condition reports come with their own module. Once it is installed, **Property
Inspections** appears in the **Accommodation** menu, and the move-in and
move-out reports are asked for by themselves, as [staff tasks](taches.md).
:::

## The reports the tasks ask for

- At a move-in, the condition report step of the [move-in
  procedure](procedure-emmenagement.md) is the **Entry condition report (état
  des lieux)** task.
- When a resident leaves a room — room change, transfer or end of stay —,
  WideCare creates the **Exit condition report (état des lieux)** task, due on
  the day of departure.

On the task, click **Fill in the état des lieux**: the report opens with the
resident, the room and the items to check. An exit report shows each item as
the entry report found it. Without an entry report, it starts from the room's
items.

Marking the report done closes its task. For a report made on paper, close the
task with **Done with a comment**.

With the [WideCare app](../soins-mobile/etats-des-lieux.md), the same tasks are
filled in and signed on the phone or the tablet, in the room.

## 1. Create the condition report

1. Open **Nursing Home → Accommodation → Property Inspections**.
2. Click **New**.
3. Select the **Resident**.
4. Check the **Date** (now by default) and the **Responsible** (you by default).
5. Choose the **Inspection Type**: **Arrival** or **Exit**. On an exit report
   made by hand, also choose the **Entry Report** to compare with.
6. **Save**: a **Reference** is assigned (prefix EL-).

:::{admonition} The room and the representative fill themselves in
:class: tip

As soon as you choose the **resident**, WideCare fills in:

- the **Room**, from their **current stay**;
- the **Resident's Representative** — the person who signs —: the legal
  representative, else the first family contact, else the resident.
- **Send the PDF to**: the resident's contact address, or the next person of
  the file who has an e-mail address.

All three remain editable; the room and the representative are required.
:::

**Tags** classify the reports as you wish; they are managed in **Nursing Home →
Configuration → Property Inspections → Inspection Tags**.

![A condition report: the representative who signs, arrival or exit, and one line per piece of equipment with its condition and its photo](../assets/screenshots/residents/etat-des-lieux-fiche.webp)

## 2. Fill in the details

Open the **Details** tab. Three buttons sit at the bottom of the list:

- **Add a line** — an item being assessed;
- **Add a section** — a heading that groups lines ("Bedroom", "Bathroom"…);
- **Add a note** — a free-text line.

For an item line:

| Column | Purpose |
|---|---|
| **Equipment** | The item, from the equipment catalogue. |
| **Label** | The name of an item that is not in the catalogue. A line has one of the two. |
| **State** | **OK** or **Not OK**, for every item before the report is marked done. |
| **Photo** | A photo of the item. |
| **Notes** | A free observation. |

On an exit report with an entry report, **At Entry** and **Notes at Entry**
show how each item was found on arrival.

Drag the handle on the left of a line to reorder the list. The **General
Observations** tab takes free text about the room as a whole.

### The equipment catalogue

The lines point to the house's **equipment catalogue**, the same one the
[rooms](chambres.md) use: the bed, the wardrobe, the television, the
bathroom… are defined once in **Nursing Home → Configuration → Rooms → Room
Equipment**.

### Reusable templates

To avoid re-entering the same list every time:

1. As a nursing home manager, create your templates in **Nursing Home →
   Configuration → Property Inspections → Inspection Templates** — a name (for example *Standard single
   room*), its **Lines** (lines, sections and notes) and its **General
   Observations**.
2. On a condition report, choose the **Inspection Template**: its content fills
   in the report, followed by the room's own equipment that the template does
   not name. Items already rated are not replaced.

A **Standard room** template comes with WideCare. A report opened from a task
uses it when the house has made no template of its own.

## 3. Follow the status

| Status | Meaning |
|---|---|
| **To do** | Created, not yet carried out. |
| **Planned** | The inspection is scheduled. |
| **Done** | Carried out and closed. |
| **Cancelled** | Abandoned. |

**Mark as Done** asks for at least one item, and a state on every item.

The buttons at the top move it on: **Plan**, **Mark as Done**, **Cancel**, and
**Reset to To do** to reopen a done or cancelled report. The kanban view shows
one column per status.

:::{admonition} A done report is locked
:class: warning

Once **Done**, the report is a finalised record: its resident, room, date,
lines and observations can no longer be edited, and it cannot be deleted. To
correct it, click **Reset to To do** — the reopening stays in its history —,
then mark it done again. Signatures drawn on the screen are erased: the report
is signed again.
:::

![The condition reports grouped by status: those to do, those done and locked, each with the resident, the room and the Arrival or Exit badge](../assets/screenshots/residents/etat-des-lieux-tableau.webp)

The search bar filters on **Arrival**, **Exit**, **To do**, **Planned**,
**Done** and **My Inspections**, and groups by **Status**, **Inspection Type**,
**Resident**, **Room** or **Responsible**.

## 4. Print the report

**Print → État des lieux** produces the PDF, named after the reference. It
holds:

- your **letterhead** and your house colour (set in the document layout);
- the **Arrival** or **Exit** badge;
- the resident, the room, the person in charge, the representative, the date
  and the tags;
- the general observations;
- the items assessed, with their state, photo and notes;
- a **summary** of the items, OK and Not OK;
- two **signature** boxes — the resident's representative and the house —
  under the place and date, "in two copies";
- a **photographic appendix**, four photos per page.

:::{admonition} Signed on the screen, or by hand
:class: info

In the [WideCare app](../soins-mobile/etats-des-lieux.md), the representative
and the house sign on the screen: the PDF shows both signatures with their
date, and its footer refers to the European eIDAS regulation. Without them,
print the report and have both copies signed by hand.
:::

On a report marked done, **Send by E-mail** writes to the contact chosen under
**Send the PDF to**, with the PDF attached. In the app, the PDF leaves by itself
when the report is completed.

:::{note}
The PDF report is written in French or Dutch: in the language of the
representative, else of the resident, else of the house; French when none of
them reads either. The e-mail that carries it follows the recipient's language.
:::

![The PDF of a condition report: arrival or departure and its reference, who, where and when, each item with its state, and the two signatures at the bottom](../assets/screenshots/residents/etat-des-lieux-pdf.webp)

## Interventions in the room

Where the technical interventions are followed, as Project tasks or as Helpdesk
tickets, an **Interventions** smart button on the report lists the interventions
made in that room during the resident's occupancy — the history the move-out
report is checked against. With Project, it shows to the Project users once a
project is ticked **Rooms maintenance**, even at 0. See
[Technical interventions](../interventions/index.md).

## Key takeaways

- The condition report is a **joint assessment**, on arrival then on exit,
  signed by the representative and the house.
- The **room** and the **representative** fill themselves in from the resident.
- Each line names an item and carries a **State** (OK / Not OK), with a photo
  and notes; **templates** save re-entering the list.
- A **Done** report is locked and kept; **Reset to To do** reopens it and
  erases the signatures.

## Going further

- [The move-in procedure](procedure-emmenagement.md)
- [Rooms and occupancy](chambres.md)
- [The resident's private furniture](mobilier.md)
- [Room change and transfer](changement-chambre.md)
