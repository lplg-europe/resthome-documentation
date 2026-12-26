---
modules: [healthcare_planning]
sectors: [mr, csj]
---

# Configure the planning

:::{rh-description}
Set up staff planning: the roles and periods to plan, the settings of the automatic planning, schedule templates and each staff member's hours and preferences.
:::

:::{rh-faq}
Where are the planning settings?
: In Planning → Configuration → Settings, or in the Settings app under Planning. They are set per establishment, by a planning administrator who also administers the database (Odoo's Access Rights). The roles, periods and schedule templates only need the planning administrator level.

Where do the roles of the planning come from?
: They are the staff roles of the Employees app. In Planning → Configuration → Roles, click Add a role and pick one from the list; a role is never typed in Planning.

What is a critical period?
: A time of day the establishment watches closely, such as rising, lunch or bedtime. It is set in the Critical periods tab of a time range and reads the staff each role needs from the grid of that time range.

What is a period?
: A kind of shift, such as Morning, Afternoon or Night, with its hours and its colour on the schedule. A shift lying for more than 80 % in a period takes it by itself; the planner can pick another one.

What is the difference between a hard and a soft preference?
: The automatic planning never breaks a hard preference ("never on Wednesdays"). A soft preference only weighs on the choice ("rather mornings").

Why does a part-time staff record show a warning?
: Because the person is planned beyond the hours of their contract, this week or this month. The warning suggests a contract amendment may be needed.
:::

The planning is configured once by a **planning administrator**, then adjusted at
the margins: a new role to plan, a period, a different typical week. The staff
needed hour by hour and the critical periods are kept by the planning managers
in the time ranges: see [Time ranges and critical periods](plages-horaires.md).

## Settings

Open **Planning → Configuration → Settings** (or the **Settings** app, section
**Planning**). The settings apply to the current establishment.

| Setting | What it does |
| --- | --- |
| **Schedule email** | The email each staff member receives with their shifts. |
| **Staff exchange their shifts** | A staff member asks a colleague of the same role to exchange a published shift; the colleague accepts, then a manager validates. See [Shifts for the staff](postes-du-personnel.md). |
| **Staff take open shifts** | When ticked, the staff take a published shift without anyone, if they hold its role. On by default. |
| **Minimum rest between two working days** | The hours kept between the end of a working day and the start of the next one. 11:00 by default. |
| **Days in a row at most** | The most days a person works in a row. 6 by default; 0: no limit. |
| **Hours of work per day at most** | 9:00 by default; 11:00 when the company's social agreements provide them; 0: no limit. |
| **Hours of work per week at most** | The most hours a person works in one week, whatever their contract, whose hours are then held over the period of the hours balance. 50:00 by default; 0: the week of the contract. |
| **Weekly rest** | The hours in a row each week keeps free. 35:00 by default; 0: not checked. |
| **Hours balance over** | The period over which the hours performed are set against the contract: **Month**, **Quarter** (default) or **Year**. |
| **Weekly flexibility** | Shown only with **Hours of work per week at most** at 0: how far a full-time contract may be planned above its week (5:00 by default). A part-time contract gets none. |
| **Late alerts** | With the Attendances app: tells the manager when a planned staff member has not clocked in some minutes after the start of their shift (**Not clocked in**), or is still clocked in some minutes after its end (**Still clocked in**); 15 minutes by default. See [Hours, balance and coverage](heures-et-couverture.md). |
| **Shift on a public holiday** | With work entries (HR officers): the work entry type of the hours worked on a public holiday, **Public holiday worked** by default, for the staff whose work entries come from their shifts. See [Work entries from attendances or shifts](prestations-presences.md). |

The automatic planning, the time ranges, the schedule templates and **Take**
keep these rules of the schedule. A shift that breaks the rest, the days in a
row, the hours of a day or the contract hours of the period is also marked
**To check**.

The **Configuration** block of the same page links to the **Roles**,
**Periods**, **Time ranges** and **Schedule templates**.

## Roles to plan

A shift is always planned for a **role** (nurse, care assistant…). The roles are
the **staff roles** of the Employees app; Planning only says which of them it
plans.

1. Open **Planning → Configuration → Roles**.
2. Click **Add a role**, pick the role from the list, then choose its **Team** and
   its **Colour**.
3. Click **Add**.

In the list, drag the rows to set the order of the roles in the schedule, and
change the team or colour in place. To stop planning a role, select it and click
**Remove from the planning**: the role stays a staff role, the schedule no longer
shows it.

- **Team** — the team an open shift of this role belongs to until someone takes
  it. It decides which users see the shift.
- **Colour** — the colour of the role's shifts in the schedule, when they have
  no period.

New roles are created and renamed in the Employees app, under
**Configuration → Roles**.

![The roles of the schedule: the Add a role button, then one line per role with its team, its colour and the staff who may hold it](../assets/screenshots/planning/configuration-roles.webp)

## Periods

A **period** is a kind of shift, with its hours and its colour on the
schedule. Open **Planning → Configuration → Periods**. Four come ready:
**Morning** (07:00–15:00), **Daytime** (08:00–17:00), **Afternoon**
(14:00–22:00) and **Night** (21:00–07:00). Rename, recolour, reorder or archive
them, or add your own:

- **Hours** — the start and end time; an end before the start means the
  period ends the next day;
- **Colour** — the colour of its shifts on the schedule;
- **Establishment** — empty, every establishment.

A shift lying for more than 80 % in a period takes it by itself, and so does a
template line. On the shift form, the planner can pick another **Period**: it
then stays when the shift is moved.

![The periods Morning, Daytime, Afternoon and Night, with their start and end time, their colour, and the handle that changes their order](../assets/screenshots/planning/configuration-periodes.webp)

## Breaks

A **break** is taken out of the hours of a shift: the planned hours, the hours
balance and the work entries leave it out, unless it is work time. The breaks
are set per salary structure type, in **Employees → Configuration → Salary
Structure Types** (HR managers), tab **Breaks**. Each line gives the **Roles**
(empty: every role), the shifts it applies to by their length (**Shift from**,
**Shift up to**), the **Break** and, when it is paid, **Work time**. A shift
longer than every line takes the break of the longest. The **Public holidays**
button of the structure shows those of its working schedule.

:::{admonition} In Belgium
:class: rh-country rh-country-be

The Belgian pack sets a **Legal minimum** of 15 minutes of unpaid break on a
shift of more than 6 hours: on the structure of joint committee 330, and on
those of joint committee 200 that had no break line. A line of your own takes
its place when its unpaid break is at least as long.
:::

## Staff records

The schedule plans **staff members** (employees). On each staff record:

- **Work** tab — the person's **Role**. It is planned as it is.
- **Payroll/Planning** tab, **Schedule** (HR managers) — beside the contract
  overview, the **Working Hours** of the contract, with its **Min. working
  time/day** and **Max. working time/day**: the shortest and longest working
  day the automatic planning gives the person. The overview shows the **Hourly
  Wage** in place of the monthly one (except with the Payroll app): from it,
  the planning administrators get the **Salary cost** of the shifts, a measure
  of the pivot and graph views of **Planning → Schedule**.
- **Payroll/Planning** tab, **Roles** — **Other planning roles**: the roles the
  person can also stand in for, besides their own. Planning managers also find
  **Schedule link**, which gives the link of the person's personal page to pass
  on, and **Renew the link**, after which the old one opens nothing.
- **Payroll/Planning** tab, **Hours** — choose **Hours over**: **Week**,
  **Month** or **Quarter** (your choice is kept for the next records). The
  read-only figures follow it: **Planned**, **Due** (the hours the working
  schedule of the contract asks for) and, with the Attendances app,
  **Performed** (the hours attended). Then come the **Contract hours per week**,
  **Part time** and the **Hours balance** with the date it is counted from.
- **Payroll/Planning** tab, **Scheduling preferences** — **Preferred Shift**,
  **Personal weekly maximum** (the most hours this person may be planned in one
  week; 00:00 = no limit of their own, the rules of the schedule apply), **Can
  Work Night Shifts** (a night: a shift with three hours, or half of its hours,
  between 22:00 and 06:00), **Can Work Weekends** (unticked: neither weekends
  nor public holidays), **Can Work Split Shifts**
  (see below), then the person's preferences.
- **Nursing Home** tab, **Sectors** — the **Assigned Sectors**: the automatic
  planning prefers a person in the sector they are assigned to.

A **Shifts** button at the top of the record opens the person's shifts.

:::{admonition} Contract amendment warning
:class: warning

When a **part-time** contract is planned beyond its hours this week or this
month, a yellow banner appears at the top of the staff record: an amendment to
the contract may be needed. A full-time contract never gets the banner: its
extra hours are held over the period of the hours balance.
:::

![The Payroll/Planning tab of a staff record: the working hours beside the contract, the other roles, the scheduling preferences, and a day marked unavailable](../assets/screenshots/planning/configuration-employe.webp)

## Scheduling preferences

Preferences are entered on the staff record (**Payroll/Planning** tab) or for
everyone in **Planning → Staff preferences**, grouped by staff member.

| Field | Meaning |
| --- | --- |
| **Strength** | **Hard**: the automatic planning never breaks it. **Soft**: it only weighs on the choice. |
| **Availability** | **Unavailable** or **Available**. |
| **Day** | The day of the week; empty = every day. |
| **Weeks** | **Even weeks** or **Odd weeks**, by the week number of the year; empty = every week. |
| **From** / **To** | The hours concerned. |
| **Sector** | Only shifts of this sector; empty = any sector. |
| **Valid from** / **Valid until** | Limits the preference to a period. |
| **Note** | A free comment. |

A hard **Available** preference restricts that day to the shifts that start
within its hours. A hard unavailability shows in red in the list, an
availability in green.

With **Staff enter their preferences** ticked in **Employees → Configuration →
Settings**, each staff member enters their own in **Planning → My
preferences**. Such a preference is **To approve** and counts for nothing until
their manager, a planner or an HR officer clicks **Approve**; the manager gets a
To Do. Changing it asks for approval again, changing only its note does not. A
staff member cannot change or remove a preference someone else set for them,
apart from its note.

## Split shifts

A **split shift** is two shifts the same working day with a break between them —
07:00 to 11:00, then 16:00 to 20:00. Nobody gets one unless their record allows
it: tick **Can Work Split Shifts** on the staff record (**Payroll/Planning** tab,
**Scheduling preferences**). The box is unticked by default.

- The automatic planning gives a split shift only to a person whose box is
  ticked; for the others, it leaves the shift open and says why: **does not
  work split shifts**.
- Two pieces of one shift cut by a leave — two hours at the doctor — are not a
  split shift. Neither are two shifts that follow each other without a break,
  nor a night.
- The box shows on the person's card in the schedule chart: **Can work split
  shifts:** yes or no.

## Critical periods

A **critical period** is a time of day when enough staff must be present:
rising, lunch, bedtime. The critical periods and the staff each role needs,
hour by hour, are set in the **time ranges**, which the planning managers keep
in **Planning → Time ranges**. A critical period reads the staff needed from
the grid of its time range. See [Time ranges and critical
periods](plages-horaires.md).

The schedule then shows, above the shifts, whether each period is covered. See
[Build the schedule](construire-le-planning.md) and [Hours, balance and
coverage](heures-et-couverture.md).

## Schedule templates

A **schedule template** holds the shifts a typical week needs. Open
**Planning → Configuration → Schedule templates** and create one:

- **Applied to** — **Week** (applied to one week), **Month** or **Quarter**
  (applied to every day of a month or of a calendar quarter, week after week).
- One line per shift: **Day**, **From**, **To** (an end before the start = a
  night ending the next day), **Role**, **Sector**, **Period**, **Staff
  member** (empty, the shift is open) and **Quantity** (identical shifts to
  create).
- **Shifts per week** counts the shifts the template lays.
- A public holiday takes the shifts of Sunday. The person of a line gets the
  shift only if the rules of the schedule allow it; otherwise it stays open.
- A note says what the template is for.

Applying a template never touches existing shifts. See [Build the
schedule](construire-le-planning.md).

A planning manager can also make a template from a schedule already built: in
the schedule chart, open the **Actions** menu (gear) and choose **Turn into a
schedule template**. The shifts on screen become the lines of a new
template, applied to a week, a month or a quarter depending on the days on
screen, each line as many times as the busiest week had it. Tick **Keep the
staff members** to keep the person of each line, then click **Create the
template**.

![A schedule template: applied to a week, a month or a quarter, then one line per shift with its day, hours, role and sector, and a line without a staff member, which stays open](../assets/screenshots/planning/configuration-modele.webp)

## Users' access

On each **user**, the **Staff planning** field sets the access level: **No
access**, **User — own published shifts and the open shifts of their role**,
**User — their team, published shifts**, **Manager — every shift, no
settings** or **Administrator — everything and the settings**. What each level
sees and does: [Staff planning](index.md).

## Learn more

- [Time ranges and critical periods](plages-horaires.md)
- [Build the schedule](construire-le-planning.md)
- [Shifts for the staff](postes-du-personnel.md)
- [Hours, balance and coverage](heures-et-couverture.md)
