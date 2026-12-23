---
modules: [healthcare_work_entry_premium, healthcare_planning_work_entry_premium]
howto_auto: true
sectors: [mr, csj, rs, gp]
---

# Premium hours

:::{rh-description}
Cut the hours worked on a Saturday, a Sunday, a public holiday, at night or in the evening into work entries of their own, so that the payroll pays them at their premium.
:::

:::{rh-faq}
How do I get the night and Sunday hours paid at a premium?
: Turn on **Premium hours** in the Employees settings, then check the bands under **Employees → Configuration → Premium Hours**. The hours worked in a band become work entries of its type when the work entries are generated.

Which band wins when two of them cover the same hour?
: The best paid one, by the pay rate of its work entry type, then the order of the list. A Saturday from 14:00 to 20:00 is all Saturday hours.

Is a leave cut into premium hours?
: No. Only the work entry types ticked **Split into premium hours** are cut — the attendances by default. A leave never is.
:::

Some hours are paid more than others: on Saturday, on Sunday, on a public
holiday, at night, in the evening. With **premium hours**, WideCare cuts a day
worked into the work entries the payroll pays at a premium — six hours of
Saturday and two hours of night, rather than eight hours of attendance.

## 1. Turn premium hours on

1. Open **Employees → Configuration → Settings**.
2. Tick **Premium hours** and save.

Turned off, nothing changes and nothing shows. Turned on, the HR officers see
the bands.

## 2. Set the bands

**Employees → Configuration → Premium Hours** lists the bands, in the order you
give them. Each band has:

| Field | Meaning |
|---|---|
| **Name** | The name of the band. |
| **Days** | The days of the week and **Public holiday**; empty = every day. A public holiday is both its weekday and **Public holiday**. |
| **From** / **To** | The hours. A band that ends before it starts crosses midnight (20:00 → 06:00); the same hour twice covers the whole day. |
| **Work Entry Type** | The type its hours get. |
| **Pay rate** | The pay rate of that type, read only. |
| **Salary Structure Type** | Only the contracts of this structure; empty = all of them. |
| **Roles** | With the Planning app: only the hours of shifts of these roles; empty = every role. |
| **Company** | Empty = every company. |

When two bands cover an hour, the **best paid** one wins (the pay rate of its
type), then the order of the list. The day of an hour is its own: the night
from Sunday to Monday is Sunday until midnight, Monday after.

The public holidays are those of the house's working schedule, plus those of
its country.

The bands of a salary structure type also show on the structure, **Employees →
Configuration → Salary Structure Types**, in its **Premium Hours** tab.

![The Premium Hours list: one line per band with its days, its hours, the work entry type sent to payroll and its rate](../assets/screenshots/planning/heures-a-supplement-liste.webp)

## 3. What is cut

Only the work entry types ticked **Split into premium hours** on their form are
cut — **Attendance** by default. A leave never is. The cut happens when the work
entries are generated, whatever they come from: the working schedule, the
attendances or the shifts of the planning. Work entries already generated
change at their next regeneration.

A shift on a public holiday drawn from the planning is already typed **Public
holiday worked**: it is not cut again.

| Shift | Work entries |
|---|---|
| Saturday 14:00 → 22:00 | 6 h Saturday, 2 h night |
| Wednesday 21:00 → Thursday 07:00 | Wednesday 3 h night; Thursday 7 h night |
| Friday 12:00 → 20:00 | 7 h attendance, 1 h evening |

:::{admonition} In Belgium
:class: rh-country rh-country-be

The bands of joint committee 330 come with the Belgian pack: Sunday or public
holiday at night, public holiday, Sunday, night (20:00 → 07:00), Saturday,
evening (19:00 → 20:00) and morning (07:00 → 08:00), each with its work entry
type. Check the rates with your social secretariat. With the export to SD
Worx, these types carry their SD Worx code, except the morning one, which you
type yourself: see
[Export of the work entries to SD Worx](../belgique/export-sdworx.md).
:::

## Going further

- [Work entries from attendances or shifts](prestations-presences.md)
- [Hours, balance and coverage](heures-et-couverture.md)
