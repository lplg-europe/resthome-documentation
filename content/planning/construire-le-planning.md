---
modules: [healthcare_planning, healthcare_gantt, healthcare_planning_gantt]
howto_auto: true
sectors: [mr, csj]
---

# Build the schedule

:::{rh-description}
Build the care staff schedule in WideCare: lay the shifts from a time range or a template, plan them automatically, correct by hand, then confirm and send the schedule to the staff concerned.
:::

:::{rh-faq}
Where do I build the schedule?
: In Planning → Schedule. It opens on the schedule chart for the current week, with one row per role and per staff member, and the Confirm, Send the schedule and Plan buttons at the top.

Does applying a template overwrite the shifts already planned?
: No. The template only creates the shifts that are missing, in draft, with the staff member of its line or without anyone. A shift identical to one of the template (same role, sector, period, start and end) counts as already there, whoever holds it.

Does Auto plan change the shifts I assigned by hand?
: No. It only fills the shifts that have nobody. A shift you assigned yourself is never taken back.

How do I cut a shift in two?
: Open the shift and click Split. Choose the time in Split at and who takes the second part in Second part for; left empty, the second part is an open shift.

What does a red shift mean?
: The shift is To check: it overlaps another shift of the same person, falls during a leave, asks for a role the person does not hold, or breaks a hard preference or a rule of the schedule. Saving is not blocked; the reason is written on the shift.

Does Auto plan keep each person in their sector?
: Not always. The sector, the preferred shift and the soft preferences only weigh on the choice: when nobody suitable is free, the shift goes to another person holding the role. The obligations are listed under step 2: the role, the contract, leaves, other shifts, rest, the weekly and daily limits, "no nights", "no weekends" and the hard preferences.

Who receives the schedule email?
: Only the staff whose shifts changed since the last sending: a new shift, a changed shift, or a shift removed or taken back to draft. Nobody else is written to.

Who receives the open shifts email?
: The staff holding the role each open shift asks for, and only for the shifts they can actually take: not busy or on leave, within the rules of the schedule and their hard preferences, the shift not started yet.
:::

The schedule is built by a **planning manager**, usually one week at a time:
lay the shifts, fill the open ones, check, confirm, then tell the staff.

## The schedule chart

Open **Planning → Schedule**. The chart shows the current week:

- **one row per role**, then **one row per staff member** holding that role; the
  **open shifts** (without anyone) come first in each role;
- on each staff row, the **hours planned against the hours of the contract**:
  orange below the contract, green at it, blue above it, red when one of the
  weeks passes the weekly maximum (the staff see their own hours only);
- the person's **leaves** grey their row, and a shift kept during a leave turns
  dark grey, marked **Leave** (see [Leave and the schedule](conges.md));
- each shift takes the colour of its **period** (of its role when it has
  none);
- a **draft** shift is hatched, an **open** shift has a dashed outline, a shift
  **to check** is red.

Use the arrows and **Today** to move in time. The scale button chooses **Day**,
**Week**, **Month** or **Quarter**, or a period of your own (**From** → **To**,
then **Apply**). Over a week or a day each shift is drawn at its hours; over a
month or a quarter, as a mark per half day. The button next to it folds or
unfolds every group.

On the chart:

- **click a shift** to open it;
- **drag a shift** to another staff member of the same role, or to another time;
- over a day or a week, **drag its right edge** to stretch or shorten it;
- **click an empty cell** to create a shift (07:00–15:00 by default);
- over a week, a month or a quarter, **drag across empty cells** of one or
  more rows: WideCare asks the hours once (**From**, **To**) and creates one
  shift per row and per day.

The chart also offers the **calendar**, **list**, **kanban**, **pivot** and
**graph** views of the same shifts.

![The schedule chart before it is sent: the number of shifts to check, a red square on a critical period, an open shift with a dashed outline, and a red shift during a leave](../assets/screenshots/planning/construire-semaine.webp)

:::{note}
On databases with the Enterprise edition of Odoo, the schedule opens on Odoo's
own Gantt chart, with the same buttons and the same banner. There, dragging
across empty cells selects them: click **Add**, give the hours and, if you
wish, the **Period**, and one shift is created per row and per day.
:::

### The banner above the chart

For managers, a banner sums up what is left to do in the period on screen. Each
counter is a button that filters the chart:

- **to check** — shifts with an issue;
- **open shift(s)** — shifts with nobody;
- **draft(s)** — shifts the staff do not see yet;
- **to send** — confirmed shifts the person concerned has not been told about.

When nothing is left: *Everything is planned, confirmed and sent.*

### Critical periods on the chart

The critical periods come from the time ranges. See [Time ranges and
critical periods](plages-horaires.md).

Over a week or a day, each role row shows **one square per critical period**,
in the colour of its coverage: **red** = not enough staff, **orange** = more than
needed, **green** = covered, **blue** = provisional, covered only with drafts.
Click a square to read the period, its hours, the role, the department when its
line names one, the **Planned / needed** hours and, for a rule per residents,
the **Residents present**. Over a month or a quarter, the role's cell of each
day takes the colour of its critical periods; hover it to read the figures. Over
a month, open **Critical periods** in the banner to read them as a table by role
and day.

### A staff member's preferences

On a staff row, the sliders button (**Preferences**, managers only) shows what
applies to the person in the period on screen: night and weekend work, preferred
shift, personal weekly maximum and their scheduling preferences.

## 1. Lay the shifts

Lay the shifts of the period from a **time range**, which also gives them to
the staff, or from a **schedule template**.

### From a time range

In the chart, click **Plan**, then **From a time range**. The window offers the
days on screen: check the **Time range**, tick **Replace its drafts** to plan
these days again, then click **Plan**. WideCare creates in draft the shifts
that cover the staff the time range asks for, hour by hour, each given to
someone the rules allow; the hours nobody can take become open shifts of 4 to 8
hours. See [Time ranges and critical periods](plages-horaires.md).

### From a template

1. In the chart, click **Plan**, then **Apply a template**.
2. Choose the **Template** and a day in the week, month or quarter to fill
   (**Week, month or quarter of**).
3. Read the summary: the shifts that already exist stay as they are; the
   missing ones will be created **in draft**, with the staff member kept on
   the template line, or without anyone.
4. Click **Apply**.

From the list view, the **Apply a template** button does the same.

## 2. Plan the open shifts automatically

Click **Plan**, then **Auto plan**. WideCare fills the open shifts of the
period on screen week by week, weekends and public holidays first. When nobody
can take a shift, it tries to move one shift it has just given to make room. A
message says how many shifts were planned, why the others stay open and which
critical periods are still short. The form of each shift left open keeps the
reason for each person, under **Left open by the automatic planning:**. A
shift already started is left alone.

The automatic planning **never** breaks:

- the role of the shift, and its department when the shift names one of its own;
- the dates of the person's contract (a contract without working hours gets no
  shift);
- the person's leaves and their other shifts at the same time;
- no back-to-back shifts: never the shift right before or after one the person
  already holds;
- the rest between two working days, the days in a row, the weekly rest and the
  hours of work per day;
- no split shift, unless the person's record allows it;
- the week's maximum: **Hours of work per week at most**, or the personal weekly
  maximum when it is lower; with that setting at 0, the contract, plus the
  weekly flexibility for a full time;
- the hours of the contract over the period of the hours balance;
- the **Min. working time/day** and **Max. working time/day** of the contract;
- "no nights" and "no weekends" on the staff record ("no weekends" also covers
  public holidays);
- the hard preferences.

Among the people allowed, it **prefers** the person assigned to the shift's
sector, the one whose preferred shift matches, the soft preferences, the person
with the most hours left in the week and the one behind on their contract hours.
It also shares out the less wanted shifts (weekends, public holidays, nights, a start before
07:00, an end after 20:00) among the people of the role over each calendar
quarter: a person who already holds more of them than a colleague steps back.
These are preferences, not obligations: when nobody suitable is free, the
shift goes to another person holding the role, even from another sector.

In the list view, select shifts and click **Auto plan** to plan only those.

## 3. Correct by hand

Open a shift, or drag it on the chart, to change the person or the time. In
**Staff member**, only the people holding the shift's role are offered.

A shift that breaks a rule turns **red** and shows the reason at the top of its
form (*overlaps another shift*, *during a leave*, *role not held*, the hard
preference broken, too short a rest, too many days in a row, too many hours in
the day, more than the contract hours of the period, *does not work split
shifts*). Use the **To check** filter to find them all.

The shift form holds the **Sector**, the **Dates**, the **Hours**, the
**Period**, **Notes** for the handover, the **Role**, the **Staff member** and
the **Team**. A shift that falls on a public holiday says so at the top of its
form.

To cut a shift in two, open it and click **Split** (planning managers):

1. In **Split at**, choose the time; halfway by default.
2. In **Second part for**, choose who takes the second part: the shift's staff
   member by default; empty, the second part is an **open shift**.
3. Click **Split**.

When the person chosen would overlap another shift, be on leave, lack the
role or break a hard preference, the window says so before the split, and the
second part is then marked on the schedule. The second part keeps the status
of the shift: split a confirmed shift, and an empty second part is published
at once as an open shift.

## 4. Confirm

Click **Confirm (n)** at the top of the chart: the drafts of the period on screen
become **Confirmed** and the staff can see them. The message says how many of
them are still to check. The button reappears as soon as new drafts exist.

When some drafts have nobody, a window says how many and offers:

- **Confirm anyway** — the shifts without anyone are published as **open
  shifts** the staff holding the role can take;
- **Confirm only the assigned ones**;
- **Cancel**.

To change a published shift without the staff seeing a half-done version, open
it and click **Back to draft**, then confirm it again.

## 5. Send the schedule

Click **Send the schedule (n)**. The window lists the **Recipients**: only the
staff whose shifts changed since the last sending. Choose a person in **Preview
for** to read the email as they will receive it, then click **Send**.

- Each person receives their shifts of the period and a **See my schedule**
  button to their personal page. → [Shifts for the staff](postes-du-personnel.md)
- A person whose published shift was **removed** or **taken back to draft** is
  written to as well, even without a shift left in the period (**Schedule change
  to announce**).
- The email goes to the person's work email, or to their private email when
  the record has no work email. Staff with neither are listed in a warning:
  they do not receive the schedule and their shifts stay **To send**.

A confirmed shift not sent yet shows a blue notice on its form.

![The Send the schedule window: the recipients whose shifts changed, the preview of the email for the person chosen, and the Send button](../assets/screenshots/planning/construire-envoyer.webp)

## 6. Send the open shifts

When shifts are still open, offer them to the staff instead of calling round.
Click **Send the open shifts (n)**. The button appears when the period on screen
has confirmed shifts with nobody, not started yet, that someone can take and
has not received yet, and when the establishment lets the staff take open
shifts. Each open shift is offered once to each person: the count and the
email leave out what they already received. A shift whose hours or role change,
or that is freed again, is offered anew.

![The schedule chart of a week with three open Infirmier shifts and one open Kinésithérapeute shift, and the Send the open shifts (4) button](../assets/screenshots/planning/envoyer-shifts-ouverts-bouton.webp)

The window lists the **Recipients**: the staff holding the role of each open
shift (any planning role when the shift asks for none). Choose a person in
**Preview for** to read the email as they will receive it, then click **Send**.

![The Send the open shifts window: the nurses and physiotherapists who receive the email, and the preview of the email for one nurse with her three open shifts](../assets/screenshots/planning/envoyer-shifts-ouverts-fenetre.webp)

- Each person receives only the open shifts **they can take**: the same check as
  **Take** — their role and team, no other shift or leave at that time, the
  rules of the schedule and their hard preferences.
- The email has a **Take an open shift** button to their personal page, where
  one tap assigns the shift. → [Shifts for the staff](postes-du-personnel.md)
- First come, first served: a shift taken by someone disappears from the page of
  the others.
- When someone takes a shift, the planner who sent it (or created it) is
  notified: who took which shift, on which day and at what time.
- The email goes to the work email, or to the private email when the record
  has no work email. Staff with neither are listed in a warning: they do not
  receive the email.

## Useful filters

In the search bar: **My shifts**, **Open shifts**, **Draft**, **Confirmed**,
**To send**, **To check**, **Upcoming**, **Public holidays**, **Exchange
requested** (when the staff exchange their shifts), and groupings by **Role**,
**Sector**, **Period**, **Staff member**, **Team**, **Status** and **Day**. The
**Actions** menu of the list also offers **Confirm**, **Send the schedule**,
**Send the open shifts** and **Auto plan** on the selected shifts.

The **Actions** menu (gear) of the schedule chart acts on every shift of the
period on screen: **Confirm the shifts**, **Send the whole schedule again** (to
everyone planned in the period, whether their shifts changed or not), **Send
all the open shifts again** (as a reminder) and **Turn into a schedule
template**.

## Learn more

- [Configure the planning](configuration.md)
- [Time ranges and critical periods](plages-horaires.md)
- [Shifts for the staff](postes-du-personnel.md)
- [Hours, balance and coverage](heures-et-couverture.md)
