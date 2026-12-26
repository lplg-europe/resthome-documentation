---
modules: [healthcare_base, healthcare_accommodation]
sectors: [mr, csj]
---

# Residents

:::{rh-description}
Managing residents in a nursing home with WideCare: the record and the stay, geriatric assessments, rooms and room changes, housekeeping, staff tasks, the move-in procedure, the condition report, private furniture and emergency calls.
:::

:::{toctree}
:hidden:

gerer-un-resident
evaluations
chambres
procedure-emmenagement
etat-des-lieux
mobilier
changement-chambre
entretien-chambres
taches
appels-urgence
/belgique/dossier-resident
/belgique/lecture-eid
:::

Everything about a resident's life in the facility, from the admission to the
daily record: **stay**, **assessments**, **room**, **move-in** and **condition
report**. The resident is the central record all the other apps build on — care,
meals and billing.

![The residents as cards: the filters on the left, one card per resident with what needs attention, and the switch between cards and list](../assets/screenshots/residents/liste-habitants.webp)

## Key principles

- **Admission**: handled in its own application, from the first enquiry to the
  move-in; it creates the resident and opens their stay. See
  [Admissions](../admissions/index.md).
- **Stay**: the period during which the resident occupies a **room**. It goes
  from **Draft** to **Confirmed** (the room is held), **Active** (the resident
  lives here) and **Ended**. It drives presence, billing and the end-of-stay
  procedures.
- **Residency**: read off the stays — **Expected**, **Present**, **Left** or
  **Deceased**.
- **Dependency assessment**: scores the resident's dependency on the scale the
  country uses; it determines the **category** declared to the health insurer,
  on which the care allowance it pays relies.
- **Room**: its occupancy follows the stays; its **housekeeping** stage is
  tracked separately.
- **Staff tasks**: the chores of the house — preparing a room, the move-in
  steps — handed to the team that does them.
- **Condition report**: a joint move-in/move-out assessment of the room and its
  equipment, signed by the representative and the facility.

:::{admonition} In Belgium
:class: rh-country rh-country-be

The dependency scale is **Katz**, the stay types are the **MR** and **MRS**
sectors, and the resident's file carries the NISS and the mutualité — see
[The resident's file in Belgium](../belgique/dossier-resident.md) and
[The Katz assessment](../belgique/katz.md). The identity can be read from the
card: see [Reading the eID card](../belgique/lecture-eid.md).
:::

## What's next

- [Manage a resident](gerer-un-resident.md) — the list, the record, the stay.
- [Geriatric assessments](evaluations.md) — MMSE, Braden, MNA, OHAT, Tinetti, MHU and pain.
- [Rooms and occupancy](chambres.md) — the board, the room record, generating the rooms.
- [The move-in procedure](procedure-emmenagement.md) — the tasks every new stay opens.
- [The condition report (move-in and move-out)](etat-des-lieux.md)
- [The resident's private furniture](mobilier.md)
- [Room change and transfer](changement-chambre.md) — now or on a later date.
- [Room housekeeping](entretien-chambres.md) — to prepare, to clean, ready.
- [Staff tasks](taches.md) — the chores of the house, by team.
- [Emergency calls](appels-urgence.md) — the call register and the duty rota.
