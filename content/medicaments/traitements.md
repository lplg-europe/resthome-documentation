---
modules: [healthcare_medication, healthcare_medical, resthome_geriatric]
sectors: [mr, csj]
---

# Treatments

:::{rh-description}
A resident's treatment in WideCare: the Add a Treatment window, the dose at each moment of the day, the days, how it is given, the allergy check, the box, and suspending, stopping or revising it.
:::

:::{rh-faq}
What is the difference between a prescription and a treatment?
: The prescription is the physician's document. Each of its lines, once the prescription is confirmed, becomes a treatment: what the resident takes, every day, on the round.

How do I add a treatment without a prescription document?
: Click **Add a Treatment** in the **Treatments** tab of the resident's record or of the Medicines workstation, or the **+** next to a resident's name on the workstation. Nurses and physicians can do it.

How do I stop a treatment?
: Open it and click **Stop**, saying why: it stops today, and what was given stays on the record. **Suspend** interrupts it from one day to another, and **Entered by Mistake** cancels a treatment of which no dose was recorded. A treatment is never deleted.

What happens to the treatments when a resident goes to hospital?
: The hospital departure suspends every active treatment. The return resumes exactly those, and asks a nurse to reconcile them with the discharge letter.

Does WideCare check allergies and interactions?
: It checks the allergies, against what the house has recorded: the resident's allergies and the allergens of the medicine, cross-reactions included. A critical allergy blocks the treatment. It does not check drug interactions: it only names another running treatment of the same class.
:::

A **treatment** is what a resident takes: one medicine, one dose, at given
moments of the day, from a start date to an end date. The round, the
pillboxes, the pharmacy orders and the medication sheet all read it.

A treatment is created two ways:

- by **confirming a prescription**: each line becomes a treatment (see
  [Prescriptions](../soins/prescriptions.md));
- with **Add a Treatment**, in the **Treatments** tab of the resident's record,
  of the care plan or of the [Medicines workstation](index.md).

## The Treatments tab

The resident's record, the care plan and the Medicines workstation show the
treatments the same way, in their **Treatments** tab. On the resident's record
and the care plan, the tab names the resident's **Documented Allergies** first.
The treatments are sorted in three lists, after a **To Accept** list while a
treatment waits for a nurse (see
“Prescribed by an external physician” below):

- **Regular** — the treatments given at their moments, those **Outside the
  Sachets** first, then those **In the Pharmacy's Sachets**;
- **If Needed** — the treatments given when needed, with what for, the maximum
  a day, the hours between doses and what was given today;
- **Paused** — the suspended treatments, with until when and why.

Each line reads the medicine, the pathology it treats, the dose at the hour of
each moment, the days, the instructions, the period and what to **Watch** (the
class of the medicine, a controlled substance, a chemical restraint, an
allergy, another treatment of the same class). Choose more columns from the
column menu (why it is out of the sachets, the dosage, the prescriber, the
prescription, the units in the box, the stock alert).

Above the lists:

- **Add a Treatment** opens the window described below;
- **Print the Medication Sheet** prints what each resident shown takes, one
  page each (the **Documents** tab of the resident's record prints it too);
- **All the Treatments** opens the list of the treatments, to search, filter,
  group or export them; its **History** filter shows those that are over.

On the workstation, the lists hold the treatments of the residents of the
sector chosen, each under the resident's name, with a **+** that adds one for
that resident. The **Treatment History** smart button, on the workstation and
on the care plan, opens the treatments that are over.

Click a line: a nurse or a physician opens the treatment in the **Add a
Treatment** window, its gestures on top; anyone else reads its form.

## Add a treatment

**Add a Treatment** asks, in order:

1. **Medicine** — type the name or the active ingredient and pick the medicine
   in the catalogue. The resident's **Known Allergies** show at the top; the
   window warns of an allergy to the medicine, and of a treatment of it already
   running.
2. **Dose and Moments** — check the **Unit**, then write the quantity under
   each moment of the day: *1*, *½*, *1/2* or *0,5*. A different quantity at
   another moment makes a treatment of its own.
3. **Days** — the **Days Given**: *Every Day*, *Every Few Days*, *Some Days of
   the Week* (every so many weeks), *Some Days of the Month* (*1, 15*) or *In
   Cycles* (so many days given, then so many days off).
4. **How Long** — the **Start Date**, then *Chronic*, *For a Few Days* (the
   **Number of Days**) or *Until a Date* (the **Last Day**).
5. **Details** — the **Prescriber**, the **Administration Route**, the **Meal
   Timing** (*Before Meal*, *With Meal*, *After Meal*, *Regardless of Meals*,
   *On Empty Stomach*), the **Prescription Reason**, the resident's
   **Pathology** it treats and the **Special Instructions**.
6. **The Resident's Box** — the **Doses Left in the Box**, which fill **Units
   in the Box**, and **Into PMI On** when the treatment is to move to the
   pharmacy's sachets later. An external physician does not see this step.

Click **Add the Treatment**, or **Add and Another** to go on with the same
resident. The treatment is on the round from its start date.

![The Add a Treatment window, step by step: the medicine, the dose under each moment of the day, the days, how long, the details, then the Add the Treatment button](../assets/screenshots/medicaments/traitements-ajouter.webp)

:::{admonition} In Belgium
:class: rh-country rh-country-be

The **Medicine** box also finds a medicine by its CNK, and its last line,
**Search in SAM**, picks a package in SAM that joins the catalogue: see [The
SAM medication database](../belgique/sam-base-medicaments.md).
:::

### The moments of the day

The moments are the house's periods of the day, in the order of the day, each
with its hour: **Nursing Care → Configuration → Care Catalogues → Periods of
the Day**. A period the house adds is a moment too. Archiving a period is
refused while it would leave a running treatment with fewer doses a day than
prescribed: give those treatments other moments first.

### If needed

Switch on **If Needed** for a treatment given when needed: the window asks the
**Dose Each Time**, **When Needed For**, **Max Doses a Day** and **Hours
Between Doses**, and skips the days. The treatment then shows the doses
**Given Today**.

An *as needed* treatment has no place on the round: the dose is given from the
resident's card in the care app, or at the desk with **New** in
**Administrations**, always with its reason. It is refused past the daily
maximum or before the interval.

### At any time

Switch on **At Any Time** for a treatment given at no moment in particular:
the window asks the **Quantity Each Time** and the **Times a Day** instead of
the moments. Each dose is owed on every round of the day, at no hour, until it
is given, and is late only once the day is over. Such a treatment never goes in
the pharmacy's sachets; the **At Any Time** filter of **All the Treatments**
lists them.

## Change a treatment

Open the treatment from the **Treatments** tab: the window shows it as it is.

- Change the dose, the moments, the days or how long, then click **Save**. A
  treatment running today is **revised**: it ends, and a new line takes over
  from the day in **Changes From**; what it gave stays on the record. A
  treatment that starts later is changed itself.
- **Save** first opens **Confirm the Changes**: a table with each thing that
  changes, **Before** and **After**, the doses moment by moment. Nothing is
  saved until you click **Confirm**; **Back** returns to the window with what
  you typed. The same table is noted on the treatment and on the care plan.
- What the house completes over time — **At the Moment of Giving** and **The
  Resident's Box**, below — is written on the treatment itself, without a
  revision.
- A paused treatment, or one that is over, is only read there: resume a paused
  one first to change it.

### At the moment of giving

What the round shows next to the dose:

- **Intake** — *Swallowed whole*, *Crushed*, *Dissolved*, *Capsule opened*,
  *In food*. A medicine marked **Do Not Crush** in the catalogue refuses
  *Crushed*.
- **Not Together With** — the resident's other medicines this one must not be
  given with; **Not Together With (Other)** for anything else (milk,
  grapefruit). When both fall on the same moment, **Given at the Same Moment**
  says so, on both treatments.
- **Prepared at the Moment** — a dose measured, dissolved or drawn up at the
  moment of giving (a syrup, drops): it is never prepared in advance in a
  pillbox.
- **Glucose Before Giving** — shown for an insulin: the app asks the blood
  glucose before the dose.

### Checks

- **Same Class** — a warning names another running treatment of the same class
  (two anxiolytics, for instance).
- **Allergies** — the medicine's allergens are compared with the resident's
  allergies, cross-reactions included. A **critical** allergy blocks the
  treatment; an allergy recorded later is written on every running treatment
  that contains it, and a critical one blocks its doses.

:::{admonition} Only what the house recorded
:class: warning

The checks read the resident's allergies and the allergens of the medicine
**the house entered**. WideCare does not check drug interactions, and does not
deduce clinical information that nobody recorded.
:::

### The resident's box

The **The Resident's Box** group follows the box the resident uses:

- **In the Pharmacy's Sachets** — the nurse ticks it when the pharmacy prepares
  this medicine in a sachet per moment; WideCare ticks it by itself only on
  the day set in **Into PMI On**. What the sachets cannot hold greys it out,
  and **Out of the Sachets Because** says why. Once ticked, it hides the
  fields of the box below: the pharmacy keeps the stock.
- **Units in the Box** — counted down at each dose given (two for *2 tablets*,
  one every two doses for *½ tablet*). When it falls to **Reorder Below**
  (7 unless changed), the box is to be ordered again.
- **Into PMI On** — the day the treatment goes into the pharmacy's sachet
  order by itself. Choose it with the pharmacy's delivery time in mind, so
  that the box lasts until the first sachets arrive. Until then the box is
  ordered again only once it is empty.
- **Stock Alert** — *To reorder*.
- **At the Pharmacy** — where the box is when it was ordered.

**Order From the Pharmacy**, among the treatment's gestures, puts the box into
the pharmacy's basket — a care assistant can do it from the treatment's form. A
treatment in the pharmacy's sachets has no such button: a missing sachet is
never ordered; it is reported at the round or at the pillbox, and the head
nurse on duty is asked to tell the pharmacy. See [Pharmacy orders](pharmacie.md).

:::{admonition} In Belgium
:class: rh-country rh-country-be

When the house's pharmacy prepares the product in its sachets, a chronic
treatment shows **Available in PMI** at that pharmacy, and **Add a Treatment**
offers **Move to PMI** at its **How Long** step: see [Medication rules in
Belgium](../belgique/medicaments-regles.md).

When the link with the pharmacy sends by the eHealthBox, WideCare tells the
pharmacy itself of a missing sachet, by a message in its eHealthBox: see [The
pharmacy link](../belgique/medicaments-lien-pharmacie.md).
:::

### The treatment's form

**All the Treatments** opens each treatment in its form, which also shows:

- **Prescription** — the prescription the treatment came from.
- **Administrations** and **Refusals** — the doses recorded.
- Tabs **Reason**, **Instructions**, **Suspension** for a suspended treatment,
  and **Why Stopped** for a stopped one.

![The record of a treatment: the buttons Stop, Revise, Suspend and Order From the Pharmacy, the doses recorded, how the dose is taken, and the units left in the resident’s box](../assets/screenshots/medicaments/traitements-fiche.webp)

## Prescribed by an external physician

What an **External Physician** adds, changes or confirms on a prescription is
**To Accept** until a nurse or the head nurse accepts it. Until then it is not
on the round, not ordered from the pharmacy, not in the sachets and not on the
medication sheet. What a nurse or the coordinating physician prescribes starts
at once. A treatment an external physician adds is in their own name:
**Prescriber** is theirs and read-only.

While something waits, a **To Accept** tab comes first in the **Treatments**
tab, on the Medicines workstation, the resident's record and the care plan.
The head nurse on duty gets the activity **Accept the treatments
prescribed**, and nurses see it under **To Do Now** on the workstation.

- **Accept** — the treatment starts. When its start date has passed, it
  starts today. One whose course is already over cannot be accepted: refuse
  it or change its last day.
- **Refuse** — say why. The treatment is never given: it goes to the
  **Treatment History** with your name and the reason, and the physician gets
  a to-do.

A change to a running treatment leaves it given as before until it is
accepted: the line shows **Revision to accept** under **Watch**. A
prescription the physician confirms over a running treatment renews it the
same way.

The external physician can still **Stop** or **Suspend** a treatment at once,
and can withdraw a line not yet accepted with **Entered by Mistake**. The
nurses decide on the pharmacy's sachets. When the stay ends, what was never
accepted is cancelled.

## The life of a treatment

The states are **To Accept**, **Active**, **Paused**, **Completed** and
**Cancelled**.

The gestures sit on top of the window, in the header of the treatment's form
and as icons on each line of the lists. Nurses and physicians use them:

- **Stop** — asks the **Reason**: the treatment stops today, its doses still
  planned leave the round, and what was given stays on the record.
- **Suspend** — **From** one day **Until** another, with the **Reason**: no
  dose on those days, and the treatment resumes by itself the day after the
  last; without a last day, until someone resumes it. Meanwhile it is listed
  under **Paused**. A suspension still to come is called off with **Cancel the
  Planned Suspension**.
- **Resume** — restarts a paused treatment now; only the moments still to come
  return on the round.
- **Revise** — in the header of the form and on each line: opens the treatment
  in the window, to change it (see above).
- **Entered by Mistake** — cancels a treatment of which no dose was recorded. A
  treatment someone was given is stopped, never cancelled.

A treatment that is over — stopped, cancelled, revised or past its last day —
leaves the tab for the **Treatment History**, which says **How It Ended**:
*Ended*, *Stopped*, *Revised* or *Cancelled*.

Changing a moment, the dates or the frequency replaces the doses still to come;
a dose already prepared in a pillbox is then flagged to take out (see
[Pillboxes and the pharmacy's sachets](piluliers.md)).

![Treatments tab of the resident's record: the buttons to add a treatment and to print the medication schedule, the Regular, If Needed and Paused lists, and the icons at the end of each line](../assets/screenshots/medicaments/traitements-onglet.webp)

## Hospitalisation: suspend, then resume

When a resident goes to hospital, the hospital takes over the treatment.

1. On the resident's record, click **Hospital departure**, and enter the moment
   and the reason.
2. Confirm: every **active** treatment is **paused**, and the window says how
   many. The **liaison pack** prints on confirmation: the document the
   hospital asks for on admission (identity, treatments, allergies, dependency,
   the hospitalisation preferences of the [anamnesis](../soins/anamnese.md)).

On the way back, **Return from hospital** resumes exactly the treatments the
departure suspended — never one a physician suspended for a reason of their
own — and the resident appears under **Back From Hospital** on the Medicines
workstation, to reconcile the treatments with the discharge letter. See
[Medication follow-up](suivi.md).

## Going further

- [Prescriptions](../soins/prescriptions.md)
- [The medication round at the desk](tour.md)
- [The medicine catalogue](catalogue.md)
- [Medicines](index.md)
