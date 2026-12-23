---
modules: [healthcare_planning, healthcare_planning_attendance]
sectors: [mr, csj]
---

# Hours, balance and coverage

:::{rh-description}
Follow the staff hours in WideCare: planned hours against each contract, the hours balance, the coverage of the critical periods and, with attendances, the hours planned against the hours worked and the late alerts.
:::

:::{rh-faq}
Where do I compare the planned hours with the contracts?
: In Planning → Reporting → Planned hours: per staff member and day, the planned hours, the hours of the contract and the difference.

What is the hours balance?
: The hours performed minus the hours due by the contract, leaves deducted, since the start of the balance period chosen in the settings (month, quarter or year). Positive: ahead of the contract; negative: behind it.

How do I know whether there were enough staff at lunch every day last week?
: Open Planning → Reporting → Critical period coverage, choose the dates and click Show. Each day, period and role is marked Not enough staff, Provisional, Covered or More than needed.

How do I see who did not come to a planned shift?
: With the Attendances app installed, each past shift shows its attended hours and an Attendance badge: Worked, Partly worked, No attendance or On leave. Planning → Reporting → Planned versus attended sums it up per staff member and day.

Who is told when a staff member has not clocked in?
: With the Attendances app and the Late alerts setting on, the staff member's manager receives a message some minutes after the start of a shift nobody clocked in for, or after the end of a shift the person is still clocked in on. Planning → Reporting → Late alerts lists them.
:::

The **Reporting** menu of Planning is reserved for planning managers. It answers
three questions: are the contracts respected, are the critical times covered,
and was the schedule actually worked.

## Planned hours

Open **Planning → Reporting → Planned hours**. Per **staff member** and **day**:

- **Planned hours** — the hours of their shifts;
- **Contract hours** — the hours the working schedule of the contract asks for,
  without deducting leaves or public holidays (the hours balance deducts
  them): a week of leave shows a negative difference;
- **Difference** — planned minus contract.

The report opens as a pivot table by week; switch to the graph or the list.
Filter on **Confirmed shifts**, **Without leave** or **This week**, and group by
**Staff member**, **Role**, **Sector**, **Team**, **Week** or **Day**. A shift
kept during a leave counts its hours of leave, and its replacement those of
whoever works them: **Without leave** shows the hours worked only.

:::{note}
The contract hours belong to a person, not to a role or a sector: grouped by
role or sector, they fall under "None".
:::

## Hours on the staff record

The **Payroll/Planning** tab of each staff record shows the person's figures.
Choose **Hours over**: the current **Week**, **Month** or **Quarter**; the
**Planned** and **Due** hours follow it, and, with the Attendances app, the
**Performed** hours (those attended). Below come the **Contract hours per week**
and the **Hours balance**, counted since the date shown beside it.

- The **hours balance** is the hours performed minus the hours due by the
  contract, leaves deducted, since the start of the balance period (setting
  **Hours balance over**: month, quarter or year), or since the first shift if
  it came later.
- Without the Attendances app, the hours performed are those of the confirmed
  shifts already finished. With it, they are the hours of the attendances.
- A **part-time** contract planned beyond its hours shows a warning on the
  record: an amendment to the contract may be needed.

The automatic planning uses this balance: a person behind on their contract
gets priority, a person ahead steps back.

## Critical period coverage

Open **Planning → Reporting → Critical period coverage**:

1. Choose the dates (three months at most).
2. Tick or untick **Count draft shifts** (ticked by default; unticked: only the
   confirmed shifts count, as the staff see them).
3. Click **Show**.

Each line gives a **day**, a **Critical period**, a **Role**, its **Department**
(when the line of the time range names one), the **Planned** and **Needed**
hours, the **Gap**, the **Residents present** (for a rule per residents) and a
**Status**:

- **Not enough staff** (red);
- **Provisional** (blue) — covered only by counting drafts, which still have to
  be confirmed;
- **Covered** (green);
- **More than needed** (orange).

Filter on **Not enough staff** or **More than needed**, or switch to the pivot
table. The same colours appear on the schedule chart, period by period. See
[Build the schedule](construire-le-planning.md).

The **Needed** hours are those the grid of the critical period's time range
asks for during the period. When no critical period of a time range applies to
the dates, WideCare says so. See [Time ranges and critical
periods](plages-horaires.md).

![The coverage of the critical periods: planned and needed hours, the gap, and a status that is red when people are missing, green when covered, orange beyond the need](../assets/screenshots/planning/couverture-liste.webp)

## Planned versus attended

When the **Attendances** app is installed, WideCare sets each shift against the
attendances of its staff member (managers only):

- on the shift, **Attended hours** gives the hours of attendance within the
  shift, and an **Attendance** badge says **Upcoming**, **Worked**, **Partly
  worked**, **No attendance** or **On leave**; the **Attendances** button opens
  the attendances concerned;
- the shift list shows the same two columns;
- the staff record adds **Performed** to its hours: the hours of attendance in
  the week, month or quarter chosen in **Hours over**.

**Planning → Reporting → Planned versus attended** sets the **Planned** hours
against the **Attended** hours per staff member and day, with the
**Difference** (attended minus planned). A difference beyond a quarter of an
hour is coloured; the **With a difference** filter keeps only those lines.

Only confirmed shifts that have already started are compared: a shift of
tomorrow has no attendance yet.

## Late alerts

With the Attendances app, the **Late alerts** setting (**Planning →
Configuration → Settings**, block **Attendances**) warns of a planned staff
member who is late, or who forgot to clock out:

- **Not clocked in** — nobody clocked in some minutes after the start of a
  confirmed shift (15 by default), unless the person is on leave then;
- **Still clocked in** — the person is still clocked in some minutes after the
  end of their shift (15 by default).

Only the shifts that start after the setting is switched on raise an alert,
one per shift and kind; WideCare checks every five minutes. The staff member's
manager, or else the manager of their department, receives a message naming
the person, the day and the hours of the shift.

Open **Planning → Reporting → Late alerts** (managers; the menu shows while an
establishment has the setting on). The list opens on the alerts **To handle**;
filter on **Not clocked in** or **Still clocked in**, or group by **Staff
member** or **Alert**. On an alert, the **Shift** and **Attendance** buttons
open them. Click **Handled** once it is dealt with, or **Reopen**.

![The late alerts: the kind of alert, not clocked in or still clocked in, the hours of the shift, and the Handled button at the end of the line](../assets/screenshots/planning/alertes-retard-liste.webp)

## Learn more

- [Configure the planning](configuration.md)
- [Build the schedule](construire-le-planning.md)
- [Work entries from attendances or shifts](prestations-presences.md)
