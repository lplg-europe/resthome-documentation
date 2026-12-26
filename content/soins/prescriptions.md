---
modules: [healthcare_medication, healthcare_medical]
sectors: [mr, csj]
---

# Prescriptions

:::{rh-description}
Receive, read and confirm the physicians' prescriptions in WideCare: by e-mail, uploaded or typed in, lines read off the PDF, a batch of several patients, confirmation into treatments, expiry and renewal.
:::

:::{rh-faq}
How does a prescription arrive in WideCare?
: Each e-mail sent to the house's prescriptions address becomes a draft prescription, its PDF beside the form. On the Medicines workstation, **Upload a Prescription** makes a draft from its PDF or photo, and **New Prescription** one typed in; you can also drop the PDF on a draft.

What happens when I confirm a prescription?
: Each line becomes a treatment of the resident, placed on the round from its start date. The prescription moves to **In Force**.

When does a prescribed medicine start?
: On the **Start Date** of its line: the day the line was added, or the later day you choose. If you confirm after that day, it starts the day you confirm.

Can WideCare read the lines of the PDF for me?
: Yes, when **Read the lines off the PDF** is set to local OCR. The lines are filled in from the PDF and shown in yellow until checked: a nurse checks each one against the PDF before confirming.

What happens when a prescription expires?
: Nothing stops by itself. The prescription shows an **Expired** ribbon, the head nurse is asked to renew it, and **Ask for a Renewal** sends the physician the lines to renew.

Who can confirm a prescription?
: Nurses and physicians. What an external physician confirms then waits for a nurse. A care assistant sees the treatments on the round, not the prescriptions to read.
:::

A **prescription** is the physician's document: the medicines, the care and a
note for the team. WideCare receives it, lets a nurse check its lines, and on
confirmation turns each line into a **treatment** of the resident — what the
round gives every day. Prescriptions are handled on the [Medicines
workstation](../medicaments/index.md) (**Nursing Care → Medicines**),
**Prescriptions** tab, and its **To Read** counter.

## Before you start

Two settings, in **Nursing Care → Configuration → General → Settings**, block
**Prescriptions**:

- **Receive prescriptions by e-mail** — give the address (alias and domain):
  each e-mail sent to it becomes a draft prescription, its PDF beside the form.
  The sender is matched to the physician.
- **Read the lines off the PDF** — **Typed by hand**, or **Local OCR
  (Tesseract)** to fill in the lines from the PDF. With OCR, set **Create a
  missing medicine from the reference catalogue from this certainty (%)**: a
  medicine read that is not in the catalogue is created when the reading is
  that sure (0 = never created, only proposed in the line's notes).

:::{admonition} In Belgium
:class: rh-country rh-country-be

A prescription sent from a physician's eHealthBox becomes a draft the same way,
and the renewal can be asked there: see [Prescriptions through the
eHealthBox](../belgique/medicaments-ehealthbox.md).

The reference catalogue is SAM: see [The SAM medication
database](../belgique/sam-base-medicaments.md).
:::

## 1. Receive the prescription

A prescription arrives as a **Draft**:

- by **e-mail** to the prescriptions address — the PDF shows beside the form,
  and the message says how the resident was found, or why not;
- with **Upload a Prescription**, in the **Prescriptions** tab of the
  workstation or above the list of prescriptions: choose one file or more, PDF
  or photo. Each becomes a draft, its document beside the form and, with OCR
  reading on, its lines read; a file of several patients, chosen alone, opens
  the batch below;
- with **New Prescription** on the workstation, typed in;
- by dropping the PDF on a draft's discussion: with OCR reading on, its lines
  are read and the form reloads.

The resident is the one the PDF names when the name, and the birth date where
one is read, point to a single resident. Otherwise choose the **Resident** by
hand. The **Physician** is the resident's attending physician until another is
said: the sender of the e-mail, the physician who opened **New Physician's
Note**, or the one you pick.

An external physician writes in their own name: **Physician** is theirs and
read-only, in a batch too. See [Coordinating and external
physicians](medecins-coordinateur-externe.md).

### A PDF of several patients

From the list of prescriptions, **Batch of Prescriptions** reads a PDF holding
several prescriptions, one patient or more per page:

1. Choose the file and click **Read the File**.
2. Check the resident proposed for each patient read — a resident is proposed
   only when the name and the birth date point to one person. Pick the others by
   hand, or untick them.
3. Click **Create the Prescriptions**: one draft per patient, with its lines.

Nothing is created before you have checked the residents.

## 2. Check the lines

On the draft, the **Lines** tab lists what the physician prescribed. When the
lines are read off the PDF, a banner reminds you to check each one against it,
and a line still missing its medicine or its dose is shown in yellow. **Read
the PDF** reads the attached PDF again when the draft has no line yet.

Open a line to set:

- **Medication** — the box of **Add a Treatment**, opened on the name read:
  the catalogue first, then the country's reference catalogue where the house
  has one; the medication manager can also create the medicine there. **Read
  As** shows the name read when no medicine was matched;
- **Dosage** — picked from the list of dosages (**Dosage Read** shows what the
  PDF said);
- **Dosage Form** and **Meal Timing**;
- **Start Date** — the day the line was added, or a later one: past days are
  greyed out;
- **End Date** — left empty for a treatment with no end. A length read off the
  PDF (*for 7 days*) counts from the start date: move the start and the end
  follows, unless you typed another end;
- **Schedule** — the **Frequency**, then the **Moments** (the house's periods
  of the day) or **Specific Times**, or **At Any Time** for a treatment given
  at no moment in particular;
- **Notes**.

When the lines are read off the PDF, a moment the prescription names
(*morning*, *evening*) ticks the house's period of that name, or else the
nearest in time. With no moment ticked, a line takes the usual moments of its
**Frequency**.

At the top of the form: **Prescription Date**, **Expiry Date** and
**Physician**.

![Draft prescription: the lines read off the PDF, each with its start and end dates, and the physician's PDF beside the form](../assets/screenshots/soins/prescriptions-brouillon-pdf.webp)

## 3. Confirm

Click **Confirm**. WideCare asks for what is missing — the resident, the
physician, at least one line, and on each line a medicine, a dose and when it is
given. It also refuses a line that ends before it starts, and a medicine the
resident already takes at the same moment: close the prescription it comes from,
or stop the treatment, first. Then each
line becomes a **treatment** of the resident, on the round from its start
date, or from today when that date has passed. The prescription moves to **In
Force**; its **Treatments** smart button and tab show the treatments it
started.

When an **External Physician** confirms it, the treatments are **To Accept**:
a nurse or the head nurse accepts or refuses each one before it is given. See
[Treatments](../medicaments/traitements.md).

A line that renews a treatment ended less than a month ago (same resident, same
medicine) keeps what the team had set on it: the intake, *not together with*,
the pharmacy's sachets and the box.

Each confirmed prescription read off its PDF teaches WideCare the medicines
and the letterheads it recognised. See [The medicine
catalogue](../medicaments/catalogue.md).

## Care and a note for the team

A prescription holds more than medicines. On the Care dashboard, **New
Physician's Note** — for nurses and physicians — opens a new one, with three
tabs:

- **Lines** — the medicines;
- **Prescribed Care** — each care with its **Frequency**, its moments and
  days, **Until** and **Instructions**;
- **Physician's Note** — what the physician saw and what the team must watch.

On **Confirm**, the medicines become treatments, the cares go on the
resident's care plan (opened or put in force if needed) and the text of the
**Physician's Note** tab becomes a **Doctor Visit** observation. A prescription
with a care or a text can be confirmed with no medicine. A care whose end date
is already past is refused.

Until you confirm, the team receives nothing. Your own drafts stay under
**Notes to Confirm**, next to the button.

## The life of a prescription

The states are **Draft**, **In Force**, **Closed** and **Discarded**.

- **Cancel** discards a draft (a prescription received twice, a wrong file);
  **Reset to Draft** brings it back.
- **Close** ends a prescription in force: the treatments it started stop
  today, except one whose renewal still waits for a nurse, which goes on
  until it is accepted. Treatments never accepted are cancelled.
- **Expiry Date** — past this day, the **Expired** ribbon shows, the date turns
  red in the list and the head nurse is asked to renew it. Nothing stops by
  itself.

### Ask for a renewal

**Ask for a Renewal** (in force, highlighted once expired) e-mails the physician
the resident and each line to renew. The physician's answer arrives as a new
draft at the prescriptions address, never on the old prescription. The request
is shown on the form (to whom, when), in the list (**Renewal Asked On**) and
under **Waiting, nothing to do** on the workstation; a new expiry date clears
it.

## Finding a prescription

**All the Prescriptions**, on the workstation, opens the list: number,
resident, physician, prescription date, expiry date, treatments and state.
Filters **Open** (default), **Draft**, **In Force**, **Closed**, **Expired**
and **Renewal Asked**; groupings **By Resident**, **By Physician** and **By
State**.

On a care plan, the **Physician Visit** button opens the resident's
prescriptions, in force or still a draft.

## Going further

- [Treatments](../medicaments/traitements.md)
- [Medicines](../medicaments/index.md)
- [The medicine catalogue](../medicaments/catalogue.md)
- [Care plans](plans-de-soins.md)
- [Coordinating and external physicians](medecins-coordinateur-externe.md)
