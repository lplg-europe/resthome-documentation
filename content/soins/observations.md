---
modules: [healthcare_medical]
sectors: [mr, csj]
---

# Observations and vital signs

:::{rh-description}
Observations in WideCare: write what you saw, with its type, priority, body location, vital signs, pain, wound or incident, the head nurse's reading of falls, and the vital signs entry with its trends.
:::

:::{rh-faq}
Where do I write an observation?
: **Nursing Care → Care → Observations → Observations**, then **New**. Or from a care task or an objective with the **Observation** button, or with **New → Observation** on the care dashboard.

What does "To read" mean on an observation?
: The observation waits for a head nurse to read it. A fall always does; the head nurse clicks **I have read it**. A fall written by the head nurse on duty counts as read; written by anyone else, it waits for the head nurse on duty.

How do I record blood pressure, temperature or weight?
: With **Vital Signs** on the resident's form or on the care dashboard. Out-of-range values show an alert at once; **Trends**, on the resident's form, draws the curves.

Can I correct an observation after saving it?
: Only its author can, while it is open. Once read by a head nurse or resolved, it is closed: a head nurse can **Reopen** it, with a reason, so that the author corrects it.

What makes a resident come up first at the next meeting?
: An observation of a critical type. Falls and incidents are always critical; the other types are set under Observation Types.
:::

An **observation** is what a carer saw, dated and signed: a change in
behaviour, a pain, a wound, a fall, a visit. Observations feed the care plan,
the [multidisciplinary meeting](reunion-pluridisciplinaire.md) and the
resident's history.

## Find the observations

- **Nursing Care → Care → Observations → Observations** — all observations.
- **Nursing Care → Care → Observations → Attention Required** — the observations flagged for attention.
- **Nursing Care → Care → Observations → Observations to read** — the observations waiting for a head nurse.

On the resident's care plan, opened with **Care Plan** at the top of their form,
**Observations** lists theirs, as a list or on a calendar.

![List of observations: the date, the resident, the type, the title, the priority and the author, with the To read label for the head nurse and the tick that records your own reading](../assets/screenshots/soins/observations-liste.webp)

## 1. Write an observation

1. Click **New**.
2. Pick the **Resident** and the **Type**: General Observation, Vital Signs,
   Wound Care, Infection, Behavior, Continence, Pain, Fall, Incident, Family
   Visit, Doctor Visit, Transfer, Other.
3. Set the **Priority**: Low, Normal, High or Urgent. A fall or an incident is
   at least High, and Urgent for a fall with a major injury or a medication
   error; **Requires Attention** is then ticked by itself.
4. Write what you saw in the **Observation** tab. **Body location** marks where,
   on a body drawing or in a list, as the house chose.
5. Tick **Requires Attention** when the team must act on it.
6. Save. The title is built from the type, the resident and the date.

The type opens its own tab:

| Tab | What it holds |
|---|---|
| **Vital Signs** | The measurements of the moment |
| **Pain** | The pain level from 0 to 10 and where it hurts |
| **Wound Care** | Photo, identification, dimensions, assessment, treatment and the decision |
| **Infection** | The site and whether a sample was taken |
| **Incident** | What happened, the witnesses |
| **Follow-up** | What was done afterwards |
| **Photos** | The photos taken |

An observation written from a care task or an objective stays linked to it.

## 2. Read the observations

- **I have read it** adds your name to **Read By**.
- An observation **To read** waits for a head nurse: the ribbon stays until a
  head nurse clicks **I have read it**.
- **Mark Resolved** closes an observation that required attention: a head
  nurse, a physician, the management or the person it was handed to does it.
- Only its author can correct an observation. Once read by a head nurse or
  resolved, it is closed: to add something, log a note in its thread.
- **Reopen** (head nurse, physician or management) lets the author correct a
  closed observation; the reason stays in its thread.
- A vital signs observation with a value outside the norms shows an **Out of
  Range** button: whoever may resolve it clicks it to mark it resolved. A to-do
  **Vital signs out of range** goes to the coordinator of the resident's care
  plan.
- When a care of the plan names a medicine that a reading calls for, the
  observation shows **If needed: the reading calls for a medicine**, with
  **Give**. See [Care plans](plans-de-soins.md).

:::{admonition} A fall always waits for a head nurse
:class: warning

A **Fall** observation stays **To read** until a head nurse has read it. Written by the
head nurse on duty, it counts as read at once. The setting **Falls** in
**Nursing Care → Configuration → General → Settings** chooses how the head nurses are
told: by an activity only, or also by email.
:::

## 3. Search the observations

Filters: **Today**, **Urgent**, **High Priority**, **Vital Alert**, **Handed to
me**, **On My Objectives**, **Not Read by Me**, **Attention Required**,
**Observations to Read**, **Observations Read**, and by type: **Vital Signs**,
**Wound Care**, **Falls**, **Incidents**, **Pain**. Group by resident, type,
priority, author or date.

## Vital signs

Click **Vital Signs** on the resident's form, or **New → Vital signs** on the
[care dashboard](tableau-de-bord.md).

1. Check the **Resident** and the date and time.
2. Read the **Last Readings** for comparison.
3. Enter what you measured:
   - **Blood Pressure** — systolic and diastolic;
   - **Vital Parameters** — temperature, heart rate, respiratory rate, oxygen
     saturation;
   - **Other Measurements** — blood sugar, weight, notes.
4. A banner warns at once of a value that calls for attention: a systolic
   pressure below 100 or from 140, a diastolic pressure from 90, a heart rate
   below 50 or above 110, an oxygen saturation below 95%, a temperature below 35
   or above 38 °C, a respiratory rate below 12 or above 20, a blood sugar below
   70 or above 180 mg/dL. The **Reference Norms** box recalls the usual values.
5. Click **Save**.

The measurements become a **Vital Signs** observation. The weight updates the
resident's record and their BMI.

### Trends

**Trends** on the resident's form, or the **Vital Signs Trends** tile of the
[care dashboard](tableau-de-bord.md), opens **Vital Signs Trends**: pick the
resident and the measure, then **View Trends** to see its curve over time, or
**Export PDF** to print it or hand it to the physician.

## Configure the observations

- **Nursing Care → Configuration → General → Observation Types** — drag the types into
  the order the meeting reads them, and mark which are **Critical**. Falls and
  incidents are always critical.
- **Nursing Care → Configuration → General → Settings** — **Body location entry**
  (drawing or list) and how a **Falls** reading is signalled: by activity only, or
  also by email.

## Going further

- [Stools and urine](selles-et-urines.md)
- [Clinical registers](registres.md)
- [The resident's medical record](dossier-medical.md)
