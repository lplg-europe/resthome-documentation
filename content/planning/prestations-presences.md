---
modules: [healthcare_work_entry_attendance, healthcare_planning_work_entry]
sectors: [mr, csj]
---

# Work entries from attendances or shifts

:::{rh-description}
Draw each employee's work entries from their attendances or from their confirmed shifts instead of their working schedule, with approved extra hours and public holidays worked as work entries of their own.
:::

:::{rh-faq}
What does "work entries from attendances" change?
: For the employees concerned, the work entry of a day is the time between their check-ins and check-outs of that day, instead of the hours of their working schedule.

Is the lunch break deducted?
: No. An employee counted from attendances clocks out and back in for the break; nothing else is deducted.

How are extra hours counted?
: The extra hours of the Attendances app are taken out of the attendance work entry. Once approved, they come back as a work entry of the type chosen on the employee; refused or still to approve, they are not counted.

What happens to time off and public holidays?
: With work entries from attendances, they keep the hours of the working schedule, as before. With work entries from shifts, time off takes the hours of the shifts it covers, and the hours of a shift on a public holiday get a type of their own.

Can the work entries come from the schedule?
: Yes, with the Planning app: choose Planning shifts as the employee's work entry source. Their confirmed shifts become their work entries, and the hours of a shift on a public holiday are typed Public holiday worked by default.

Can I change the attendances of a day already validated?
: The work entries of a day that holds a validated work entry are not regenerated.
:::

By default, an employee's **work entries** follow their **working schedule**:
the hours they are supposed to work. For staff whose hours vary from day to day,
WideCare can draw the work entries from the **attendances** they clock, or from
their **confirmed shifts** in the Planning app, instead.

:::{note}
Work entries from attendances are for databases on the Community edition of
Odoo. The Enterprise edition has its own attendance-based work entries.
:::

## Count an employee from their attendances

1. Open the employee's record, tab **Payroll** (**Payroll/Planning** with the
   Planning app; HR managers).
2. In **Work Entries From**, choose **Attendances**.
3. In **Overtime Work Entry Type**, choose the type the approved extra hours
   become. Leave it empty to count every hour attended as attendance
   (*Counted as attendance*).

From then on:

- the attendance work entry of a day is the time between the check-ins and
  check-outs of that day; **nothing is deducted for lunch**, the employee clocks
  the break; the Attendances app reads these employees the same way;
- the **extra hours** computed by the Attendances app are taken out of the
  attendance work entry; **approved**, they become a work entry of the
  overtime type; refused or still to approve, they are not counted;
- **time off** and **public holidays** keep the hours of the working schedule;
- a check-in, a check-out, a corrected attendance or an approved or refused
  extra hour **regenerates the work entries of its day**, unless that day holds
  a validated work entry.

![The Payroll/Planning tab of an employee: Work Entries From set to Attendances, and the work entry type of the extra hours](../assets/screenshots/planning/prestations-presences.webp)

## Count an employee from their shifts

With the Planning app, the work entries can also come from the **confirmed
shifts** of the schedule:

1. Open the employee's record, tab **Payroll/Planning** (HR managers).
2. Under **Schedule**, beside the contract, set **Work Entries From** (or
   **Work Entry Source**) to **Planning shifts**.

From then on:

- the work entries of a day are the confirmed shifts of the employee; a night
  shift is cut at midnight between its two days, and an unpaid break is left
  out;
- **time off** takes the hours of the confirmed shifts it covers, under the type
  of the time off; in a week where it covers a shift, its days without one give
  nothing;
- a **public holiday** without a shift gives nothing in a week where the person
  has shifts;
- in a week not planned yet, time off and public holidays give the hours of the
  working schedule (nothing on a flexible schedule);
- the hours of a shift on a public holiday get the type chosen in **Planning →
  Configuration → Settings**, block **Work entries**, setting **Shift on a
  public holiday**: **Public holiday worked** by default;
- a shift confirmed or taken back to draft, moved or given to someone else
  **regenerates the work entries of the days it touches**, within the period
  already generated.

![The same tab with Work Entries From set to Planning shifts: the hours come from the confirmed shifts](../assets/screenshots/planning/prestations-planning.webp)

## Read the work entries

With the work entries from attendances installed, the **Employees** app gets a
**Work Entries** menu (HR officers), with:

- **Work Entries** — the work entries of every employee;
- **Work Entry Types** — the types they use, the overtime type included.

## Learn more

- [Premium hours](heures-a-supplement.md)
- [Hours, balance and coverage](heures-et-couverture.md)
- [Staff planning](index.md)
