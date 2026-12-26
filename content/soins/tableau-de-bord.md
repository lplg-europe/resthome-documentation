---
modules: [healthcare_medical, resthome_geriatric]
sectors: [mr, csj]
---

# The care dashboard

:::{rh-description}
The dashboard of the Nursing Care app in WideCare: the day in figures, what is waiting in the medicines and the care plans, the residents to keep an eye on, today's agenda and one tile per care screen, for the whole house or one sector.
:::

:::{rh-faq}
Can I see only my sector on the dashboard?
: Yes. Pick the sector in the **Sector** block; **The whole house** shows everything again. The choice applies to the counters, the lists and the tiles.

How do I record a fall or a hospital departure from the dashboard?
: Click **New** and pick what to record: a care task, an observation, vital signs, a multidisciplinary meeting, a fall, a wound, a restraint, a hospital departure or return, or an anamnesis.

Can I keep the screens I use most at the top?
: Yes. Click the star of a tile: it moves to **Favourites**, at the top of the dashboard.
:::

The **Dashboard** is the home page of the **Nursing Care** app
(**Nursing Care → Dashboard**). It is built for the start of a shift: the day in
figures, what is waiting, who to watch, and a door to every care screen.

![The care dashboard, with an arrow to each block: the sector, the day, the New button, the residents to keep an eye on, the agenda, the Medicines and Care Plans cards, the tiles](../assets/screenshots/soins/tableau-de-bord-vue.webp)

## Choose the sector

The **Sector** block lists the sectors of the house. Pick one to narrow the
whole dashboard to its residents, or **The whole house** to see everything.

![Wing B picked in the Sector block: its name shows under the title and the figures follow](../assets/screenshots/soins/tableau-de-bord-secteur.webp)

On a tablet, the side panel is folded: the button at the left of the title
opens it.

## The strip of the day

- **Presence** — who is in the house, who is away and who is back today, plus
  the day centre's visitors when the house has one.
- **Today's care** — the care tasks of the day, moment by moment: done out of
  planned, with the missed ones in red.
- **Movements** — the admissions and departures of the day, the admissions of
  the last 7 days and the deaths of the week.

Each figure opens the matching list.

![The strip of the day: the presences at the left, today's care from morning to night in the middle, the movements at the right](../assets/screenshots/soins/tableau-de-bord-journee.webp)

## Medicines and care plans

Two cards always stand under the figures:

- **Medicines** — the doses still to give, the treatments to accept, the prescriptions
  to read, the missed doses, the boxes to order… The card opens the
  [Medicines workstation](../medicaments/index.md).
- **Care Plans** — the reviews overdue or coming, the drafts and the plans
  being revised. The card opens the [care plans](plans-de-soins.md).

![The Medicines and Care Plans cards, each with its red number and the detail of what is waiting](../assets/screenshots/soins/tableau-de-bord-medicaments-plans.webp)

## Keep an eye on, agenda, recently opened

- **Keep an eye on** — a short list of residents who need a second look, each
  with its reason: an observation requiring attention, a return today or a stay
  in hospital.
- **Today's agenda** — the meetings, the visits of the physician and of the
  specialists, and the birthdays of the day.
- **Recently opened** — the residents you opened last.

A click on a resident opens their record.

![The side panel: the residents to keep an eye on with the reason of each, today's agenda and the residents opened last](../assets/screenshots/soins/tableau-de-bord-a-surveiller.webp)

## The tiles

The tiles are grouped in three blocks:

| Block | Tiles |
|---|---|
| **Today** | Today's Care, My Assigned Care, To Assign, Observations, Observations to read, Vital Signs, and Today's attendance when the house has a day centre |
| **Follow-up** | Vital Signs Trends, Objectives, Record Reviews, Multidisciplinary Meetings, Evaluations to Validate |
| **Record** | Residents, Medical Record, Allergies, Anamneses, and the registers: Falls, Wounds, Restraints, Continence, Infections, Procedures, Isolations |

A red number on a tile counts what is left to do behind it. Click the star of a
tile to pin it under **Favourites**.

![The star clicked on a tile, the tile then shown under Favourites, and the red number of what is left to do](../assets/screenshots/soins/tableau-de-bord-tuiles.webp)

Drag a tile to move it inside its block. **Reset my layout**, at the top, puts
the tiles back in their original order.

:::{admonition} In Belgium
:class: rh-country rh-country-be

**Follow-up** also holds **Katz Evaluations**, and **New** offers **Katz
evaluation**: see
[The Katz assessment](../belgique/katz.md).
:::

## Record something new

Click **New** at the top of the dashboard and choose:

- **Care task**, **Observation**, **Vital signs**, **Multidisciplinary
  meeting**;
- **Fall** — an observation already filed as a fall, which a head nurse is
  asked to read;
- **Wound**, **Restraint** — a new entry in the register;
- **Hospital departure or return** — see
  [Hospital departure and return](hospitalisation.md);
- **Anamnesis**.

![The New menu open on the list of what can be recorded, with the New Physician's Note and Round Sheet buttons beside the title](../assets/screenshots/soins/tableau-de-bord-nouveau.webp)

Next to the title, nurses and physicians also have **New Physician's Note**
(see [Prescriptions](prescriptions.md)) and, while they have drafts, **Notes to
Confirm**. **Round Sheet**, beside them, prints the care of the day.

## Going further

- [Care tasks](taches-de-soins.md)
- [Observations and vital signs](observations.md)
- [Clinical registers](registres.md)
