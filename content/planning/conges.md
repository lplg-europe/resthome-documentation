---
modules: [healthcare_planning, healthcare_planning_holidays]
sectors: [mr, csj]
---

# Leave and the schedule

:::{rh-description}
What happens to the planned shifts when a staff member is on leave, how many hours a time off counts, and what comes back when the leave is cancelled.
:::

:::{rh-faq}
What happens to a confirmed shift when a leave is validated?
: The person keeps it, marked as leave, and an open draft copy appears beside it for the planner to give to someone else.

How many hours does a time off count?
: The hours of the confirmed shifts it covers. In a week not planned yet, the count follows the working schedule.

The leave is cancelled: does the shift come back?
: Yes, when nobody has taken the replacement: the open copy goes and the person works the shift again.
:::

Record time off as usual, in the **Time Off** app. The schedule follows as soon
as the time off is validated; while it waits for approval, the schedule chart
shows it as **Time off to approve**.

## The shifts during a leave

- The shifts the leave covers stay with the person. On the schedule chart they
  turn dark grey, marked **Leave**, and their hours count as hours of leave.
- Beside each of them, WideCare creates an open copy in **draft**. Change it if
  needed, give it to someone or let **Auto plan** do it, then confirm it: the
  staff see it once confirmed.
- When the shift was published, its planner gets a To Do to replace the person,
  and the time off lists the shifts to replace.
- A leave of a few hours cuts the shift: the hours worked stay a shift, and only
  the hours of leave are kept and replaced.
- A shift already started is left as it is, unless a leave of a few hours
  begins during it.
- While its replacement exists, a kept shift cannot be moved or given to someone
  else: change the replacement.
- The personal page does not list the shifts kept during a leave.

When a staff record is archived or a contract ends, the shifts to come become
open, and the planner gets a To Do to replace the person.

## When the leave is cancelled

When a leave is refused, cancelled or shortened, the open copies nobody holds
are removed and the person works their shift again. If someone has already taken
a replacement, those hours stay with the replacement. The time off records what
was given back.

## How many hours a time off counts

A request is counted from the planned shifts:

- it counts the hours of the confirmed shifts it covers, unpaid break left out,
  and the days they start on;
- in a week where it covers a shift, a day without a shift counts nothing;
- in a week where it covers none, such as a week not planned yet, the working
  schedule is counted; for someone on a flexible schedule who is paid on their
  shifts, that week counts nothing;
- a single half day, or a few hours, counts as that part of a day.

The count is made when the request is created or changed: it does not follow a
schedule changed afterwards. The lists of time off and allocations show an
**Hours** column with its total.

Some time off stands for days the planning does not plan at all, such as a
parental leave or a medical part-time. Tick **Creates a planning shift** on its
type, in **Time Off → Configuration → Time Off Types** (unticked by default):
each of its days without a shift then gets one, of an average day of the working
schedule, counted in the planned hours and paid as that time off.

## Who sees whose leaves

The staff see their own leaves only. Planners, HR officers and the people who
approve time off also see those of others.

## Learn more

- [Build the schedule](construire-le-planning.md)
- [Work entries from attendances or shifts](prestations-presences.md)
