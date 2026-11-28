---
modules: [resthome_mr_ehealth]
sectors: [mr]
---

# Collective holidays

:::{rh-description}
Organise a group trip in WideCare: register the residents taking part, watch the 14-day yearly quota and keep track of the notice given to each health insurance fund before departure.
:::

:::{rh-faq}
How do I record a group trip in WideCare?
: Create a collective holiday: give it a name, the departure and return dates, the destination, and the residents taking part. WideCare counts the days and checks each resident's yearly quota.

How many days of collective holiday is a resident entitled to per year?
: Fourteen days per calendar year. WideCare shows, for each resident selected, the days already taken this year plus this trip, and highlights in red anyone who would go over.

When must the health insurance funds be notified?
: At least two weeks before departure. WideCare warns you in the record's log if you mark the trip communicated with a shorter lead time, but does not block it — a shorter notice may be justified.

Does WideCare send the notification to the health insurance funds?
: No. Communicate to OAs records that the funds were told, with one line per resident in the record's log, and moves the trip to Communicated to OAs. Nothing is sent to the funds from this record: the home notifies each resident's fund itself.

Can I cancel a collective holiday?
: Yes, as long as it is not marked Done. A cancelled trip can be reset to draft if the plan comes back on.
:::

A **collective holiday** is a group trip: the seaside, the mountains, a few days
away. The health insurance funds must be told in advance, and each resident is
entitled to a limited number of days per year. WideCare keeps the trip, its
participants and their quota on one record, and tracks when the funds were
notified.

Menu: **Billing → Facturation → Residents → Collective Vacations**.

## 1. Create the trip

1. Give the trip a **name** — something recognisable, such as the destination
   and the year.
2. Enter the **departure** and **return** dates. WideCare counts the days,
   **both dates included**.
3. Note the **destination** in free text.
4. Add the **residents** taking part.

:::{admonition} The return cannot precede the departure
:class: note

WideCare refuses a return date earlier than the departure date — a simple guard
against a slip that would otherwise distort every day count.
:::

## 2. Watch the quota

Each resident is entitled to **14 days of collective holiday per calendar
year**. As soon as you add residents, WideCare shows, for each of them:

- the days **already taken** this year, across the other trips;
- the days of **this trip**;
- the **total**, highlighted in red if it goes beyond 14.

![Collective holiday record with its dates, the day count, the quota check per resident in red beyond 14 days, and Communicate to OAs](../../assets/screenshots/efact/vacances-collectives-fiche.webp)


:::{admonition} A warning, not a block
:class: tip

WideCare flags the overrun but lets you proceed: the decision belongs to the
facility, which may have grounds for it. What matters is that nobody discovers
the overrun after the fact.
:::

## 3. Notify the health insurance funds

Notify each participating resident's health insurance fund yourself, by the
channel the fund expects. Then click **Communicate to OAs**: WideCare writes one
line per resident in the record's log — the trip, its dates, its length and its
destination — and moves the trip to **Communicated to OAs**.

:::{admonition} WideCare does not send the notification
:class: important

**Communicate to OAs** records that the funds were told; it sends **nothing** to
them. No eHealth message and no Annexe 7 leave from this record. The
notification to each fund remains the home's job.
:::

:::{admonition} Two weeks' notice
:class: warning

The funds must be notified **at least two weeks before departure**. If you click
**Communicate to OAs** with a shorter lead time, WideCare records a warning in the
record's log but does not block it — a late departure may be justified, and the
trace is what matters.
:::

:::{admonition} Not linked to billing
:class: note

The record does not touch the billing period: it creates no absence and changes
no allowance day.
:::

## Statuses

| Status | Meaning |
|---|---|
| **Draft** | Being prepared. |
| **Communicated to OAs** | You recorded that the funds were notified. |
| **Done** | The trip has taken place (**Mark Done**). |
| **Cancelled** | Called off; can be reset to draft. |

## Key takeaways

- One record covers the whole trip: **dates, destination, participants**.
- The **14 days per year** quota is checked per resident, with the year's
  running total.
- **Communicate to OAs** records the notice, one line per resident; the home
  notifies each fund itself.
- Notify **two weeks ahead**; a shorter notice warns without blocking.

## Further reading

- [Absences and hospitalisations](../../facturation/absences.md)
- [Agreements (eAgreement)](eagreement.md)
- [Manage a resident](../../residents/gerer-un-resident.md)
