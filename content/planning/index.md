---
modules: [healthcare_planning]
sectors: [mr, csj]
---

# Staff planning

:::{rh-description}
The Planning application plans the care staff's shifts by role and sector, checks the staff needed at critical times, and sends each person their schedule.
:::

:::{rh-faq}
What is the Planning application for?
: It builds the schedule of the care teams: shifts by role, sector and team, drafted, then confirmed and sent to the staff. It also compares the hours planned with each contract and with the staff needed at critical times of the day.

Do I need the Care application to use Planning?
: No. Planning is an application of its own on the home screen. It uses the sectors, the teams and the staff records, not the residents' care records.

Who sees what in Planning?
: Depending on their level, a user sees their own confirmed shifts and the open shifts of their role, or also the confirmed shifts of their team. A manager sees and plans every shift and keeps the time ranges. An administrator also changes the roles, the periods and the schedule templates, and the settings when they also administer the database.

Do the staff see a shift as soon as it is created?
: No. A new shift is a draft, seen only by the planners. It becomes visible to the staff when it is confirmed, and the staff concerned are told when the schedule is sent.

Can a staff member take a free shift?
: Yes, when the setting allows it: a confirmed shift without anyone appears in Open shifts, and anyone holding its role can take it, from the back office or from the personal page opened from the schedule email.
:::

:::{toctree}
:hidden:

configuration
plages-horaires
construire-le-planning
conges
postes-du-personnel
heures-et-couverture
prestations-presences
heures-a-supplement
/belgique/export-sdworx
:::

The **Planning** application organises the **shifts of the care staff**: who
works, in which **role**, in which **sector**, from what time to what time. It
has its own tile on the home screen and does not need the care records: the
people who build the schedule and those who read it do not all work in the
residents' files.

![A week of the schedule: one row per staff member under their role with their planned hours, one coloured bar per shift, the arrows to change week and the other views](../assets/screenshots/planning/index-semaine.webp)

## How it works

1. **Configure** the roles and periods to plan and, if you use them, schedule
   templates (administrator). → [Configure the planning](configuration.md)
2. **Say the staff needed**, hour by hour and role by role, in a time range,
   with its critical periods (managers).
   → [Time ranges and critical periods](plages-horaires.md)
3. **Lay the shifts** in draft: from the time range, which also gives them to
   the staff, or from a template.
4. **Plan the staff**: let **Auto plan** fill the open shifts, then adjust by
   hand. A shift that breaks a rule is marked **To check**.
5. **Confirm** the drafts: the staff now see them.
6. **Send the schedule**: only the people whose shifts changed receive an
   email, with a link to their personal page.
   → [Build the schedule](construire-le-planning.md)

The staff read their shifts in **My shifts** or on their personal page, and take
an **open shift** when one is offered to their role.
→ [Shifts for the staff](postes-du-personnel.md)

## Main menus

- **Schedule** — every shift, opened on the schedule chart, with the calendar,
  list, kanban, pivot and graph views.
- **My shifts** — your own published shifts.
- **Exchange requests** — the exchanges of shifts asked between colleagues,
  while the setting **Staff exchange their shifts** is on.
- **Open shifts** — the confirmed shifts that still have nobody.
- **Time ranges** — the staff needed hour by hour and the critical periods
  (managers). → [Time ranges and critical periods](plages-horaires.md)
- **Staff preferences** — the availabilities and wishes of each staff member
  (managers).
- **My preferences** — your own, when the staff enter their preferences.
- **Reporting** — **Planned hours**, **Critical period coverage** and, with the
  Attendances app, **Planned versus attended** and **Late alerts** (managers).
  → [Hours, balance and coverage](heures-et-couverture.md)
- **Configuration** — **Settings**, **Roles**, **Periods**, **Schedule
  templates** (administrators). **Settings** also asks for Odoo's **Access
  Rights**, held by whoever administers the database.

## Access levels

The level of each person is set on their **user**, in the **Staff planning**
field:

| Level | Sees | Does |
| --- | --- | --- |
| **No access** | Nothing | — |
| **User — own published shifts and the open shifts of their role** | Their own confirmed shifts and the confirmed open shifts of their roles | Takes an open shift of their role and asks for exchanges, when the settings allow it |
| **User — their team, published shifts** | The confirmed shifts of their team, their own shifts and the shifts without a team | Takes an open shift of their role and asks for exchanges, when the settings allow it |
| **Manager — every shift, no settings** | Every shift | Keeps the time ranges, applies templates, plans automatically, confirms, sends the schedule, edits preferences |
| **Administrator — everything and the settings** | Everything | Also the settings, roles, periods and schedule templates |

:::{note}
A user whose staff record has no team is not limited to one team: they see
every confirmed shift.
:::

At the **User — own published shifts and the open shifts of their role**
level, a staff member sees no draft, no shift or leave of a colleague and no
critical period above the schedule.

## Care tasks and the schedule

When the care records are installed, the confirmed shifts can also be used to
share out the day's care tasks between the care staff on duty. This is a care
setting, off by default; while it is off, nothing about it shows in the care
screens. See [Automatic assignment of care tasks](../soins/assignation-automatique.md).

## Going further

- [Configure the planning](configuration.md)
- [Time ranges and critical periods](plages-horaires.md)
- [Build the schedule](construire-le-planning.md)
- [Leave and the schedule](conges.md)
- [Shifts for the staff](postes-du-personnel.md)
- [Hours, balance and coverage](heures-et-couverture.md)
- [Work entries from attendances or shifts](prestations-presences.md)
- [Premium hours](heures-a-supplement.md)
- [Automatic assignment of care tasks](../soins/assignation-automatique.md)

:::{admonition} In Belgium
:class: rh-country rh-country-be

The hours worked in the month go to SD Worx as a file: see
[Export to SD Worx](../belgique/export-sdworx.md).
:::
