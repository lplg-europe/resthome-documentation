---
modules: [resthome_geriatric]
sectors: [mr, csj]
---

# Clinical registers

:::{rh-description}
The WideCare clinical registers — restraint, falls, continence, wounds, infections, invasive procedures and isolation — opened, re-evaluated on a rhythm, turned into planned care and closed for each resident.
:::

:::{rh-faq}
Which registers does WideCare provide?
: Seven: restraint, falls, continence, wounds, infections, invasive procedures and isolation. They record **events**, over time, for one resident.

Where are the registers?
: In the **Nursing Care** app, under **Care → Registries**. Each register has its own menu and its tile on the care dashboard.

What is the difference between a register and an assessment scale?
: A register records events — a fall, a wound, an isolation. A scale measures a state at a given moment: Braden, MNA, Tinetti, MMSE, the pain scales. The scales are described under [Geriatric assessments](../residents/evaluations.md).

Who can reopen a closed register?
: A head nurse for restraints, falls and infections, the management for wounds. Continence, procedure and isolation entries have no **Reopen**: open a new one. A register stays open as long as the situation lasts and is closed when it is over.

Does lifting a chemical restraint stop the medicine?
: No. A banner on the restraint names what is **Still given**, until a nurse or a physician stops the treatment.

Does a register change the care plan by itself?
: No. **Add to the care plan** proposes a care built from what the register observed; you decide what goes on the plan.
:::

**Clinical registers** are the memory of what happened: a fall, a wound, an
episode of infection. Each register follows one theme, for one resident, over
time — which is what an inspection, a handover or a family conversation needs.

## The seven registers

All under **Nursing Care → Care → Registries**:

| Register | What it records |
|---|---|
| **Restraint Registry** | Every restraint measure, its reason, its prescription, its consent and its checks |
| **Fall Registry** | The fall-risk assessments and the falls |
| **Continence Registry** | The continence situation and the toileting programme |
| **Wound Registry** | Wounds, their care and their healing |
| **Infection Registry** | Infection episodes and the measures taken |
| **Procedure Registry** | Invasive devices: catheter, venous line, tube, stoma… |
| **Isolation Registry** | Isolation measures and their follow-up |

:::{admonition} A register is not a scale
:class: note

A register records **events**. A **scale** measures a state at a given moment —
Braden, MNA, Tinetti, MMSE, the pain scales. They are filled in from the
resident's record or from the [care app](../soins-mobile/evaluations.md), and
are described under [Geriatric assessments](../residents/evaluations.md).
:::

## What every register shares

- A state: **Active** or **Closed**. A restraint that is over reads **Ended**.
- **Re-evaluation Every** (weeks), with the **Next Evaluation** and the **Last
  Evaluation**. A register due for re-evaluation shows up in the
  [multidisciplinary meeting](reunion-pluridisciplinaire.md); the restraint
  register also has the filter **Needs Re-evaluation**.
- An **Evaluations** tab: each re-evaluation records what was seen and the
  **Decision** taken.
- **Close** when the situation is over (**Close the infection** on an
  infection, **Lift Isolation** on an isolation, **Close / Stop** on a
  restraint). **Reopen** a restraint, fall or infection (head nurse) or a wound
  (management) if it comes back.
- **Add to the care plan** (restraint, fall, wound): turns what the register
  observed into a proposed care; you decide. **Care Lines** shows the care
  that came from it.
- Beside the list, a graph and a pivot table count the entries, month by month
  and by type.

## Restraint

1. Pick the **Restraint Type**: Bed Rails, Pelvic Belt, Wheelchair Tray, Wrist
   Restraint, Vest Restraint, Probe / Staple, Chemical Restraint (Medication),
   Other. The managers change this list under **Nursing Care → Configuration →
   General → Restraint Types**.
2. Write the reasons and the **Danger Assessment**, the **Limbs concerned** and
   the **Alternative Measures** tried first. A chemical restraint shows its
   treatments instead of the limbs: see below.
3. Record the **Medical Prescription** — the **Prescribing Physician**, the
   date, the planned duration in days, **When** the restraint applies and how
   often it is checked — and the **Consent**, from the resident, their legal
   representative or a family member.
4. The **Logs** tab notes each placement, removal and check, with the skin and
   comfort. The [WideCare app](../soins-mobile/habitants.md) writes them from
   the bedside.

Once the restraint is **Active**, **Add to the care plan** proposes a
**Restraint check** care at the moments it applies. However the restraint ends, these checks stop; those already
done or missed stay on record.

:::{admonition} In Belgium
:class: rh-country rh-country-be

A restraint decision runs 7 days at most: renew it after re-evaluating. The
treating physician countersigns it, recorded with **Countersign**; on a **To
Confirm** restraint this also puts it in force. Changing the resident, the type,
**When** or the duration erases the countersignature. So does a treatment added,
linked or revised on a chemical restraint, unless the physician who
countersigned does it.
:::

**New Evaluation** re-evaluates the measure: maintain, stop or change the
modality. **Close / Stop** ends it. Where the law requires the physician's
countersignature, **Countersign** records it (a nurse or a physician).
Filters: **Active**, **Needs Re-evaluation**, **Ended**.

An **Ended** restraint can no longer be changed: a head nurse can **Reopen**
it to correct it. When a stay ends or the resident dies, the restraint in
force ends that day.

![A restraint entry: the buttons New Evaluation, Close / Stop, Add to the care plan and Countersign, then the resident, the type of restraint and the danger assessment](../assets/screenshots/soins/registres-contention-fiche.webp)

### The treatments of a chemical restraint

The medicines of a chemical restraint are listed on it, under **Treatments of
the Restraint**. They are on the round like any other treatment, but only a
nurse or a physician gives them, never a care assistant.

Once the restraint is **Active**, a nurse or a physician can:

- click **Add a Treatment**: the [Add a Treatment](../medicaments/traitements.md)
  window opens for the resident, with the prescribing physician, the reasons and
  the last day of the restraint already filled in; change them if needed;
- pick a treatment the resident already takes in **Link a Running Treatment**,
  then save the restraint.

Each line shows the medicine, the dosage, the moments, the period and the state,
with the usual icons to revise, suspend or stop the treatment. The broken chain
unties a treatment **linked by mistake**. Once a dose has been given for the
restraint, the treatment stays in the register: stop it instead.

![The treatments of a chemical restraint: the Add a Treatment button, the Link a Running Treatment box and the list of the treatments with their icons](../assets/screenshots/soins/registres-contention-traitements.webp)

:::{admonition} Lifting the restraint does not stop the medicine
:class: warning

**Close / Stop** ends the restraint, not its treatments: some medicines are
tapered off. A banner names what is **Still given**, until a nurse or a physician
stops it.
:::

### The decision circuit

With **Restraint decision circuit** ticked in **Nursing Care → Configuration →
General → Settings**, block **Clinical Records**, a new restraint is followed
from the request to its end:

1. It starts **New**. Describe the **Alternative Measures**, choose the
   **Prescribing Physician**, then click **Inform the physician**: they receive
   an e-mail and the restraint is **To Confirm**.
2. Once the physician has confirmed, click **Activate**: the restraint is
   **Active**. In an emergency, **Activate** a **New** one without waiting.
3. **Inform the family** e-mails the resident's contact persons and ticks
   **Family Informed**.
4. **Close / Stop** makes it **Ended**.

**Cancel** drops a **New** or **To Confirm** restraint. Once the physician or
the family has been informed, a restraint is cancelled, not deleted.

The circuit adds **Objective**, **Release Periods** and **Lifted When**, which
the e-mails carry, and the filters **New**, **To Confirm** and **Cancelled**. The
restraint is re-evaluated every week. An e-mail that could not be delivered
shows a warning on the restraint.

With the setting off, a new restraint is **Active** at once and a **Monitoring**
block holds the re-evaluation rhythm and its notes.

## Falls

An entry is either a **Risk Assessment** or a **Fall Incident**.

- **Risk assessment** — the **Morse Fall Scale**: history of falling, secondary
  diagnosis, ambulatory aid, IV or heparin lock, gait, mental status. The score
  gives **Low**, **Moderate** or **High Risk**.
- **Fall incident** — the hour, the location, the witnesses, the circumstances,
  the **Injury Severity** (No Injury, Minor, Moderate, Major), the **Injured
  Zones** on a body map, the actions taken, whether the physician and the
  family were notified, and **Photos**.
- **Preventive Measures** — environment adapted, walking aid provided,
  medication reviewed, footwear adapted, lighting improved.

:::{admonition} Every fall is read by a head nurse
:class: warning

A fall waits for a head nurse's reading: a banner says so until a head nurse
clicks **I have read it**. For a serious fall, a banner reminds that the family
has not been informed yet: **Inform the family** prepares the email to the
resident's contact persons.
:::

A fall written as an observation opens its entry in the fall register by
itself, prefilled, for the nurse to complete; the observation's **Register
Entry** button leads to it. A fall creates a record review. Filters: **Assessments**, **Incidents**,
**Active**, **High Risk**, **To Read**, **Read**.

![The fall register: one line per fall with the severity of the injury, where on the body, and the head nurse’s reading](../assets/screenshots/soins/registre-chutes-liste.webp)

## Continence

The **Type** of incontinence, its **Frequency** (Occasional, Frequent,
Permanent) and the **Toileting Program**. Decisions at re-evaluation: maintain,
change the protection, start a toileting programme, refer.

## Wounds

The **Wound Type**, its **Location** on the body map, the **Date of Onset**
and its **Origin**, the stage for a pressure ulcer, the exudate, edges and
tissue, and the **Wound State**: **Open**, **Healing**, **Healed** or
**Reopened** (with the **Date Healed**). Tabs: **Initial Assessment**,
**Evaluations**, **Documents**, **Notes**.

Decisions at re-evaluation: continue the current care, change the dressing
protocol, refer to a specialist, escalate, mark healed. Filters: **Open**,
**Healing**, **Healed**, **Reopened**, **Pressure Ulcers**.

![A wound in the register: its type, its state, the place on the body map, and the tabs with the evaluations and the documents](../assets/screenshots/soins/registre-plaies-fiche.webp)

## Infections

The site, the origin, a **Multi-resistant** ribbon, the sample, the
**Antibiotic Therapy**, whether isolation is required and the coordinating
physician informed, and the **Outcome**: Ongoing, Ended, Cured,
Hospitalised, Deceased. Tabs: **Management** and **Evaluations**.

## Procedures

The device — Urinary Catheter, Venous Line, Gastrostomy (PEG), Nasogastric
Tube, Tracheostomy, Oxygen Therapy, Stoma, Drain, Other — with **Replacement
Every** (days), the **Replacement Due** date and whether a **Medical
Prescription** is on file. Decisions: maintain, replace, remove, refer.

## Isolation

The **Precaution Type** (Contact, Droplet, Airborne, Protective Isolation),
single room, signage at the door, family informed, and whether a physician
prescribed it (a warning shows when not). Tabs: **Reason and Criteria**,
**Related Infections**, **Evaluations**. Decisions: maintain, downgrade the
precautions, lift. **Lift Isolation** closes it.

## What feeds the registers

- The **WideCare app** writes into the registers from the bedside: a fall
  observation, a wound observation with its photo and its measurements, a
  continence observation. See [Observations](../soins-mobile/notes.md).
- An observation of a wound or an infection offers **Open in the wound
  register** or **Open in the infection register**. A fall or a continence
  observation opens its entry by itself; **Register Entry** leads to a fall's,
  a wound's or an infection's.
- The [multidisciplinary meeting](reunion-pluridisciplinaire.md) can ask for a
  new entry (**Register a fall**, **Open a wound register**…) as a care task to
  plan. A restraint is different: the meeting opens, evaluates and lifts it on
  the spot.

## Going further

- [Observations and vital signs](observations.md)
- [Geriatric assessments](../residents/evaluations.md)
- [Care plans](plans-de-soins.md)
