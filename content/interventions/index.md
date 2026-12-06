---
modules: [healthcare_accommodation_helpdesk, healthcare_accommodation_project]
sectors: [mr]
---

# Technical interventions

:::{rh-description}
Technical interventions in the residents' rooms with WideCare: a Project task or a Helpdesk ticket linked to the resident, the room and the stay, and its full cost.
:::

:::{rh-faq}
What is a technical intervention in WideCare?
: A repair or a job in a resident's room, linked to the resident, the room and the stay, with what it cost: a task of a project, or a ticket of a Helpdesk team, ticked **Rooms maintenance**.

Project or Helpdesk: which app do I use?
: The **Project** app comes with every edition of Odoo: see [Interventions with the Project app](projet.md). The **Helpdesk** app only exists in the Enterprise edition.

What does an intervention cost?
: The products used, the time spent (from the timesheets) and, when an outside provider did the job, their vendor bill. WideCare adds them up in **Intervention Cost** on a task, in **Ticket Cost** on a ticket.

Where do I find the interventions of a room or a resident?
: On the room, the resident's record and the stay: an **Interventions** button lists them, as soon as there is one.

Is the intervention billed to the resident?
: Only if you decide so, with **Bill the intervention** on the task or the ticket. See [Interventions with the Project app](projet.md) or, with Helpdesk, [Billing an intervention](facturer.md).
:::

:::{toctree}
:hidden:

projet
suivre-une-intervention
facturer
:::

A dripping tap, a broken bed rail, a lamp to replace: the technical team handles
the residents' rooms in the **Project** app or in the **Helpdesk** app. WideCare
turns the tasks of a project, or the tickets of a team, ticked **Rooms
maintenance** into **interventions**: each one knows the resident, the room and
the stay concerned, and adds up what it cost.

## Project or Helpdesk

| | Project app | Helpdesk app |
| --- | --- | --- |
| Edition of Odoo | Every edition | Enterprise only |
| An intervention is | A task of a project ticked **Rooms maintenance** | A ticket of a team ticked **Rooms maintenance** |
| Its total | **Intervention Cost** | **Ticket Cost** |
| To read | [Interventions with the Project app](projet.md) | This page, [Following an intervention](suivre-une-intervention.md) and [Billing an intervention](facturer.md) |

## What an intervention brings together

| Part | Where it comes from |
| --- | --- |
| **Resident**, **Room**, **Resident Stay** | Chosen on the task or the ticket; the room and the stay are filled in from the resident |
| **Products** | The products used, valued at their cost |
| **Timesheets** | The time spent by the technicians, valued at their hourly cost |
| **Vendor Bill** | The invoice of an outside provider, when the job was subcontracted |
| **Intervention Cost** or **Ticket Cost** | The total of the three |

## Set up the Helpdesk team

Interventions in the **Helpdesk** app rely on its timesheets. Once Helpdesk is
installed:

1. Open **Helpdesk → Configuration → Helpdesk Teams** and the team that
   handles the rooms (or create one).
2. Tick **Rooms maintenance**. **Timesheets** turns on with it: the time spent
   is part of the cost.
3. Save.

Only the tickets of a team with **Rooms maintenance** show the **Resident**,
**Room** and **Resident Stay** fields and the **Products** tab. The other
Helpdesk teams are left as they are.

The ticket's **Requestant** is the person who asked for the intervention —
the resident by default.

:::{admonition} Billing to the resident
:class: note

When intervention billing is installed, the same setting also asks for an
**Intervention Service Product**: see [Billing an intervention](facturer.md).
:::

## What's next

- [Interventions with the Project app](projet.md) — set up, value, bill and report interventions in the Project app.
- [Following an intervention](suivre-une-intervention.md) — create, value and find interventions in Helpdesk.
- [Billing an intervention](facturer.md) — charge the cost of a ticket to the resident.
- [Rooms](../residents/chambres.md)
