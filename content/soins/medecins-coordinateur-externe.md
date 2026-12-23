---
modules: [healthcare_base, healthcare_medical, healthcare_medication]
sectors: [mr, csj]
---

# Coordinating and external physicians

:::{rh-description}
The two physician roles of WideCare: the coordinating physician of the house, who sees every resident, and the external physician, who sees only their own patients. Where the role is set and what each one does.
:::

:::{rh-faq}
Which residents does an external physician see?
: Only those whose **Attending Physician** or **Deputy Physician** they are.

Does what an external physician prescribes start at once?
: A medicine waits for a nurse to accept it. A prescribed care goes on the care plan as soon as the prescription is confirmed.

Why does an external physician see no resident?
: The contact of their user is not the one chosen as **Attending Physician** or **Deputy Physician** on the residents' records.
:::

WideCare keeps two physician roles apart. The **Coordinating Physician** is the
physician of the house: every resident and every care app. The **External
Physician** is a resident's own doctor: their patients only.

## Give the role

1. Open **Settings → Users & Companies → Users**, then the user.
2. In the **Access Rights** tab, under **Nursing Home**, tick **Coordinating
   Physician** or **External Physician**.
3. For an external physician, leave **Access Level** on **No Access** and tick
   no other role of the house: another role opens more than their patients.

## Link an external physician to their patients

1. In **Contacts**, open the contact of their user and tick **Is a Doctor**.
2. On each patient's record, in the **Identity** tab, choose that contact as
   **Attending Physician** or **Deputy Physician**.

## What each one does

The coordinating physician sees every resident and every care app. What they
prescribe starts at once.

The external physician works on their own patients only:

- reads the resident's record and family contacts;
- writes prescriptions, observations, care plans, register entries,
  assessments and the care schedule;
- adds supplements to their patients' envelopes, where supplements are managed;
- countersigns a restraint where the law requires it;
- reads, without changing them, the personalised support plan (PSP), the doses
  given, the meals, the drinks and the stools and urine.

Closed to them: **Care Tasks**, the Medicines workstation, meetings, group
activities, the waiting list, the WideCare app, hospital departures, rooms,
stays, admissions, billing, contacts, the reporting dashboards and WideCare AI.

## What an external physician prescribes

- They prescribe in their own name. On a prescription, **Physician** is theirs
  and read-only, even when the resident has another attending physician; so is
  **Prescriber** in **Add a Treatment**.
- A medicine they add, change or confirm is **To Accept** until a nurse or the
  head nurse presses **Accept**, or **Refuse** with a reason. See
  [Treatments](../medicaments/traitements.md).
- A care they prescribe goes on the care plan as soon as the prescription is
  confirmed. See [Prescriptions](prescriptions.md).

:::{admonition} In Belgium
:class: rh-country rh-country-be

An external physician signs the Katz of their patients; a head nurse or the
coordinating physician validates and renews it. See
[The Katz assessment](../belgique/katz.md).
:::

## Going further

- [Care plans](plans-de-soins.md)
- [Prescriptions](prescriptions.md)
- [Treatments](../medicaments/traitements.md)
