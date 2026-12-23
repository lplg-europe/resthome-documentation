---
howto_auto: true
modules: [healthcare_accommodation_project, resthome_project, healthcare_inspection_project, healthcare_accommodation_project_mobile]
sectors: [mr]
---

# Interventions with the Project app

:::{rh-description}
Technical interventions as tasks of the Project app in WideCare: the rooms maintenance project, the resident, room and stay, the products, time and vendor bill that make the cost, the billing to the resident and the requests sent from the WideCare app.
:::

:::{rh-faq}
Which edition of Odoo does it need?
: Any: the **Project** app and its timesheets come with every edition. In the Enterprise edition, the **Helpdesk** app can carry the interventions instead: see [Technical interventions](index.md).

Who sees the interventions?
: The users of the Project app. The **Interventions** buttons of the room, the resident, the stay and the condition report only show to them; the care staff report a problem from the WideCare app.

Does a room change rewrite past interventions?
: No. The room and the stay are copied onto the task when the resident is chosen. A later room change leaves the task as it was.

At what price is an intervention billed?
: At its **Intervention Cost**: products, time spent and vendor bill. The price of the service product does not matter.
:::

In the **Project** app, a project ticked **Rooms maintenance** holds the
technical interventions of the house: each task is a repair or a job in a room,
linked to the resident, the room and the stay, with what it cost. The Project
app and its timesheets come with every edition of Odoo.

## 1. Set up the rooms maintenance project

1. Open **Project → Configuration → Projects** and the project that holds the
   interventions (or create one).
2. In the **Settings** tab, block **Sales & Invoicing**, tick **Rooms
   maintenance**, right under **Billable**. **Timesheets** turns on with it:
   the time spent is part of the cost.
3. Save.

Only the tasks of a project with **Rooms maintenance** show the **Resident**,
**Room** and **Resident Stay** fields and the **Products** tab; the other
projects are left as they are. Untick it, and the project's tasks leave the
**Interventions** buttons.

When intervention billing is installed, the setting also shows the
**Intervention Service Product**, filled in with **Technical Intervention**:
the service that carries an intervention billed to the resident.

## 2. Record an intervention

1. In the project, create a task: a title, and what is to be done.
2. Choose the **Resident**. WideCare fills in the **Room** and the **Resident
   Stay** they occupy at that moment. Correct the room if the job took place
   elsewhere.
3. In the **Products** tab, add a line per product: **Product**,
   **Description**, **Quantity**, **Unit Cost**. The description and the cost
   come from the product, and stay as they were even if the product changes
   afterwards.
4. In the **Timesheets** tab, the technicians record their time. The **Cost**
   column values each line at the employee's hourly cost.
5. When an outside provider did the job, choose their invoice in **Vendor
   Bill** (**Products** tab). Its untaxed amount counts, converted into your
   currency if needed; a cancelled bill no longer counts.

At the bottom of the **Products** tab, **Products Cost**, **Timesheets Cost**
and **Vendor Bill Cost** add up to the **Intervention Cost**. In the project's
task list, the **Intervention Cost** column gives the total of each task and of
the list; the **Resident** and **Room** columns can be added from the optional
columns.

<!-- screenshot to add: an intervention task, Products tab with the cost totals -->

## 3. Bill the intervention

Billing an intervention is a decision of the administration: by default, an
intervention is only valued.

On the task, click **Bill the intervention**. WideCare adds one line to the
resident's supplement envelope of the current month — or of the next month
still open, when that month has been invoiced — with the **Intervention Service
Product**, the task's number and title, and the **Intervention Cost** as price.
The envelope opens, the task's thread notes the billing, and the **Billed**
button of the task leads back to it.

The billing is refused when the task has no **Resident**, when the project has
no **Intervention Service Product**, when the **Intervention Cost** is zero, or
when the resident has no active stay.

A cost that moves afterwards — a timesheet added, a vendor bill cancelled —
moves the billed line too, as long as the month's envelope is open and the line
not invoiced; the task notes each change. See
[Supplements](../facturation/supplements.md).

## Find the interventions

An **Interventions** button lists the tasks, as soon as there is at least one:

- on the **room** — every intervention in that room;
- on the **resident's record** — every intervention concerning them;
- on the **stay** — the interventions of that stay.

On a [condition report](../residents/etat-des-lieux.md), the **Interventions**
button lists the tasks in **that room for that resident**: what happened in the
room while they lived there. It shows as soon as a project has **Rooms
maintenance**, even when there is none.

A task created from these lists is already linked to the room or the resident,
and lands in the rooms maintenance project when there is only one.

## Requests from the WideCare app

In **Nursing Home → Configuration → General → Settings**, block **Technical
Interventions**, choose the **Technical interventions project**: a project with
**Rooms maintenance**. Each house of a group chooses its own. Without a project,
the WideCare app offers no way to report a technical problem.

The care staff then report a problem where they see it:

- **Technical** on a resident's sheet — the problem is in the resident's room;
- **Technical intervention** in the **+** of the bottom bar, or **Technical** in
  **New task** — in the room of the resident whose sheet is open, otherwise for
  the house, in a room or in none.

They say what the problem is, add up to three photos and tap **Send to the
technical team**. The request becomes a task of the project, in its first
column and assigned to nobody; its thread keeps the photos and the name of
whoever reported it. Above the form, the screen lists the open requests of the
room — or of the whole house — so that a problem is not reported twice.

The technical team — the maintenance staff, the managers and the users of the
Project app — has a **Technical** tile in **Apps**, with the number of requests
still open, and closes a request from the phone with **Mark done**.

![The Technical intervention screen on the phone: the open requests, the problem in one sentence and its photos](../assets/screenshots/interventions/telephone-demandes.webp)

## What's next

- [Technical interventions](index.md)
- [Rooms](../residents/chambres.md)
- [Condition report](../residents/etat-des-lieux.md)
- [Supplements](../facturation/supplements.md)
