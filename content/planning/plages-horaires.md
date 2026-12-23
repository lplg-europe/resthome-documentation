---
modules: [healthcare_planning]
sectors: [mr, csj]
---

# Time ranges and critical periods

:::{rh-description}
Say how many care staff each role needs, hour by hour, in a time range, watch its critical periods above the schedule, and plan the shifts that cover it.
:::

:::{rh-faq}
What is a time range?
: The staff an establishment or a department needs over a typical week: one line per role, the days it applies to and the people needed in each hour of the day. The planning managers keep them in Planning → Time ranges.

What is a critical period?
: A time of day watched more closely, such as rising, lunch or bedtime. It belongs to a time range and reads the staff needed from its grid: above the schedule, the hours planned of each role are set against the hours the grid asks for.

What does Plan do?
: It creates draft shifts that cover the time range over the days you choose, each given to someone the rules allow. The hours nobody can take become open shifts of 4 to 8 hours. The staff see nothing until you confirm.

Can I plan the same days again?
: Yes. Tick Replace its drafts: the draft shifts an earlier run of this time range made over these days are deleted first. Every other shift stays and counts as planned.
:::

A **time range** says how many people of each role the establishment needs,
hour by hour, over a typical week. It is the starting point of the schedule:
WideCare plans the shifts that cover it, and watches its **critical periods**
above the shifts.

## Create a time range

Open **Planning → Time ranges** (planning managers) and create one:

1. Give it a name, for example "Care, standard week".
2. **Responsible** — the person who keeps these needs up to date; you, by
   default. The **Mine** filter of the list shows the time ranges you are
   responsible for.
3. **Department** — the department these needs belong to; empty, each line
   names its own, or none.
4. **Sectors** — where the residents present are counted and the shifts
   read; empty, the whole establishment.
5. **Valid** — the first and last day the time range applies; empty, always. A
   time range with dates (a summer, for example) replaces, on its days, the lines
   of the same role and department of a time range without dates that covers the
   same department and sectors.
6. In the **Staff needed per hour** tab, add one line per role.

Each line holds:

- **Department** — the department of the line, the time range's by default;
- **Role** — a role the planning plans;
- **Days** — the days of the week the line applies to;
- **Rule** — **Headcount**: each cell gives the people needed. **Per residents
  present**: each cell gives the people needed for the number of residents in
  **Residents**, and follows the residents present that day, rounded up;
- one cell per hour, from **0h** to **23h** — the people of the role needed at
  the same time in that hour (**0h** is midnight to one in the morning).

The foot of the grid gives the total of each hour. Two lines of the same role
and department that apply on the same day add up.

:::{note}
With **Per residents present**, the residents counted are those staying in
the rooms of the time range's sectors that day, **minus the residents away**
that day (hospital stay, holiday). For a day care centre, they are the
residents expected that day.
:::

![A time range: the Plan button, the dates it is valid, then one line per role with its days and the people needed hour by hour](../assets/screenshots/planning/plages-horaires-fiche.webp)

## Critical periods

A **critical period** is a time of day watched more closely: rising, lunch,
bedtime. In the **Critical periods** tab of the time range, add one line per
period:

- a name (rising, lunch, bedtime…);
- **From** and **To** — an end before the start means the period ends the
  next day;
- **Days** — the days it applies to.

A critical period has no staff needed of its own: it reads them from the grid
of its time range, role by role, and applies only while its time range is
valid. Above the schedule, it shows the hours planned of each role against the
hours the grid asks for. Only shifts held by someone count. Drafts count too,
provisionally: a period covered only thanks to drafts shows **Provisional**, in
blue. See [Build the schedule](construire-le-planning.md) and [Hours, balance
and coverage](heures-et-couverture.md).

## Plan from a time range

1. Open the time range and click **Plan**, or click **Plan**, then **From a
   time range**, at the top of the schedule chart.
2. Check the **Time range** and the days, **From** and **To** (three months
   at most). From the time range, the window offers next week; from the
   chart, the days on screen.
3. To plan these days again, tick **Replace its drafts**: the draft shifts an
   earlier run of this time range made over these days are deleted first.
4. Click **Plan**.

WideCare then:

- gives the open shifts of these days, for the roles of the time range, to
  someone first, as **Auto plan** does;
- counts every shift already planned, held or open: a second run adds
  nothing;
- asks on a public holiday for the staff of a Sunday, and creates nothing in
  hours already begun;
- wherever a line still lacks people, creates a shift that lasts as long as
  the need, within the **Min. working time/day** and **Max. working
  time/day** of the person's contract (4 to 8 hours when the contract sets
  none);
- gives it to someone holding the role, and of the line's department when it
  names one, whom the leaves, the contract, the hard preferences, the rest,
  the week's maximum and the contract hours of the period allow, never with
  two shifts on the same day;
- among them, prefers the person who holds the fewest less wanted shifts this
  calendar quarter (weekends, nights, a start before 07:00, an end after
  20:00), then the soft preferences, the home sector and the hours left;
- turns the hours nobody can take into **open shifts** of 4 to 8 hours.

The shifts are created **in draft**, in the time range's sector when it has
only one. A message says how many shifts were planned and, for those left
open, why. Then correct, confirm and send the schedule as usual. See [Build
the schedule](construire-le-planning.md).

:::{note}
A draft shift you change by hand (person, hours or role) is yours:
**Replace its drafts** no longer deletes it.
:::

![The Plan from a time range window: the time range, the box that replaces its drafts, the days to fill, and the Plan button](../assets/screenshots/planning/plages-horaires-planifier.webp)

## Learn more

- [Configure the planning](configuration.md)
- [Build the schedule](construire-le-planning.md)
- [Hours, balance and coverage](heures-et-couverture.md)
