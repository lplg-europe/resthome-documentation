---
modules: [resthome_day_care, resthome_day_care_funding]
howto_auto: true
sectors: [csj]
---

# The staffing norm

:::{rh-description}
The yearly staffing norm check of a day care centre (CSJ): billed days, staff in FTE, compensation, and the effect on the forfait.
:::

:::{rh-faq}
What does the check decide?
: Whether the centre holds the staffing norm its forfait depends on. Below it, the forfait of the whole billing year is reduced by 20 %, by 50 %, or withdrawn.

Which period does it measure?
: The four quarters from 1 July, two years before the billing year, to 30 June of the year before it.

Does computing the check change the invoices?
: No. The verdict reaches the billing only once a manager applies it: the FTE are typed by hand, and a half-filled check must not empty a year of invoices.

Some months of the year are already invoiced. What then?
: Applying the verdict lists them in the check's chatter: an invoice already posted needs a credit note, a month generated but not invoiced takes the new price once it is generated again.
:::

A day care centre is paid its forfait in full only if it employs the
**staffing norm**. Once a year, the check compares the staff actually present
with what the norm asks for the number of users, and gives the verdict for the
**whole billing year**, 1 January to 31 December.

The check is found under **Forfait → Day care staffing norm**. When the Forfait
application is not installed, it is in the billing application: **Day Care
Billing → Day care staffing norm**, or **MR/MRS/CSJ Billing → Day care staffing
norm** in a nursing home that also runs a day care centre. It is reserved to
managers.

## 1. Open the check

Create a check for the **Billing Year**. The reference period fills itself:
1 July two years before, to 30 June of the year before — for the 2027 forfait,
1 July 2025 to 30 June 2026.

## 2. Collect the billed days

Click **Collect the billed days** (1): the four quarters, **Q1 Days** to
**Q4 Days**, are filled with the CSJ forfait days claimed from the health
insurers over the reference period — what was claimed, not what was lived.
A centre whose reference period predates WideCare types its four quarters in.

The **Average Users** is the billed days divided by **250** — a day care centre
opens some 250 days a year, not 365.

## 3. Enter the staff

Click **Add the staff rows** (2), then enter, per qualification and per
quarter, the FTE of the centre's own staff:

- **Nurse A1** and **Nurse A2**;
- **Care assistant**;
- **Physio / occupational / speech therapist**;
- **Reactivation staff**.

Two columns correct the quarters on each row:

- **Maribel FTE (deducted)**: the « Maribel » contracts included in the
  quarters. They do not count towards the norm.
- **Shared with MR/MRS (FTE)** and **Day care share (%)**: staff who also work
  in the rest home, not typed in the quarters, and the share of their time
  spent in the day care centre.

**Present** is then the average of the four quarters, less the Maribel FTE,
plus the shared staff's day care share.

### A newly approved centre

A centre approved too recently to have four quarters behind it ticks **Newly
Approved**. The check then reads a single day, the **Snapshot Day**:

- **Users on the Snapshot Day** replaces the billed days of the quarters;
- each staff row asks for its **FTE on the snapshot day** instead of the four
  quarters.

## 4. Read the verdict

For every 15 users, the norm asks for:

| Qualification | FTE per 15 users |
| --- | --- |
| Nurses (A1 and A2 together) | 0.75 |
| Care assistants | 2.03 |
| Physio, occupational and speech therapists | 0.35 |
| Reactivation staff | 0.60 |

A surplus in one qualification may make up a shortage in another, within
limits:

- an A1 nurse surplus fills a reactivation shortage — up to 20 % of that norm;
- an A2, then an A1 nurse surplus fills a care assistant shortage — without
  limit;
- a reactivation, then a therapist surplus fills a nurse shortage, then a care
  assistant shortage — up to 20 % of that norm each;
- a therapist shortage is never made up.

The **Lowest Norm Held**, after compensation, decides the **Verdict** (4):

| Lowest norm held | Forfait of the billing year |
| --- | --- |
| 100 % or more | Due in full |
| From 90 % to under 100 % | Reduced by 20 % |
| From 75 % to under 90 % | Reduced by 50 % |
| Under 75 % | No forfait |

**Forfait** shows the daily forfait of the year, **Forfait Payable** what
remains of it after the **Forfait Reduction**. In the staff table, each row
shows under **Norm Held** the share of its norm it holds after compensation: a
row under 100 % shows in orange, under 75 % in red, and the row with the lowest
share decides the verdict. The two nurse rows share one norm: the **Nurse A2**
row carries the **Norm**, **After Compensation** and **Norm Held** of all the
nurses, A1 and A2 together; the **Nurse A1** row shows 0 in these columns, and
its 0 % never counts in the verdict.

![A staffing norm check: the verdict banner, a norm held at 91.8 % by the therapists, the four quarters of billed days, and the staff rows with their FTE, norm and norm held](../../assets/screenshots/centre-de-jour/12-norme-personnel.webp)

In the list of checks, a year whose norm is held shows in green, a reduced
forfait in orange and a withdrawn forfait in red.

### Print the check

**Print → Staffing norm check** prints the check for an inspection: the billed
days and users of the four quarters, the staff of the centre in FTE, and the
norm and result after compensation of each qualification.

## 5. Apply the verdict to the billing

Click **Apply to billing** (3) and confirm: every CSJ forfait of the billing year
is then claimed at the reduced amount. Until then, the blue banner says so:
the invoices still carry the full tariff.

- The action is refused while the FTE are empty.
- A year is billed under **one** verdict: a second check cannot be applied to
  the same year.
- The chatter of the check lists the months of the year already generated:
  a posted invoice needs a **credit note**; a month generated but not invoiced
  takes the new price once it is **generated again**.

**Stop applying it** puts the full tariff back, and lists the months generated
under the reduction in the same way.

:::{warning}
Under 75 % of the norm, no forfait is claimed at all: the month produces no
forfait line — never a claim at 0.00 EUR — and the period says **Forfait
withdrawn by the sector**.
:::

## What's next

- [Billing a day care month](facturation.md) — what the verdict changes on the month.
- [Institutional allowance](../forfait/index.md) — the allowance of a rest home, computed from its own staff.
