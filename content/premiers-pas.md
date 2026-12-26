---
modules: [healthcare_base, healthcare_accommodation, healthcare_accommodation_billing, lplg_license, healthcare_industries]
sectors: [mr, csj, rs, gp]
---

# Getting started

:::{rh-description}
Log in to WideCare, find the apps, read a dashboard, follow the guided tours and find your way around a screen.
:::

:::{rh-faq}
Why don't I see every app?
: Each role sees the apps it works with. A caregiver does not see Billing, a cook does not see Admissions. Ask your administrator if an app you need is missing.

Where are the dashboards?
: In the **Nursing Care**, **Billing** and **Meals** apps, which open on their own dashboard. The **Nursing Home** app opens on its menus: residents, accommodation, configuration and reports.

How do I restart a guided tour?
: Click the **?** menu at the top of the screen and choose the tour. The tours appear only when your establishment has switched them on.

Who is WideCareBot?
: The signature of the messages the system writes itself in the history of a record: a reminder, a notification, a change made automatically.
:::

This guide introduces WideCare in a few minutes: logging in, the apps, the
dashboards, the guided tours and the parts of a screen.

:::{admonition} A new house?
:class: tip

To fill an empty database in the right order, from the rooms to the first
invoices, follow [Put the house into service](configuration/mise-en-route.md).
:::

## Logging in

1. Open your browser at the address provided by your facility.
2. Enter your **email address** and your **password**.
3. Click **Log in**.

:::{admonition} Sign in with WideCare
:class: tip

On a space registered with the WideCare portal, the login page also offers
**Sign in with WideCare**: the owners of the space on the portal enter with
their portal account, without another password. It opens the WideCare user
with the same login; no user is ever created that way.
:::

:::{admonition} Forgot your password?
:class: note

Use the **Reset password** link on the login page, or ask your
administrator.
:::

## The apps

WideCare is organised into apps, reached from the **main menu** (the grid
icon, top left). They are listed in the order of a resident's journey:

| App | What it's for |
|---|---|
| **Admissions** | Every request for a place, from the first call to the move-in. See [Admissions](admissions/index.md). |
| **Nursing Home** | Residents, rooms, stays, staff tasks, the family portal, reports and the configuration. See [Residents](residents/index.md). |
| **Billing** | Billing periods, supplements, absences and invoices. See [Billing](facturation/index.md). |
| **Nursing Care** | The care dashboard, care plans, observations, evaluation tools, clinical registers and the Medicines workstation. See [Care](soins/index.md) and [Medicines](medicaments/index.md). |
| **Care Tasks** | The care tasks planned for each resident. See [Care tasks](soins/taches-de-soins.md). |
| **Meals** | Menus, diets, textures and the meal round. See [Meals](repas/index.md). |
| **Supplements** | The supplements billed to residents (hairdresser, telephone…). See [The Supplements app](facturation/application-supplements.md). |
| **Planning** | The staff schedule. See [Staff planning](planning/index.md). |
| **Sign** | Documents signed online or on the spot. See [Electronic signature](documents/signature.md). |
| **Serviced Living** | Serviced residences: units, contracts, calls and requests. See [Serviced residences](residences-services/index.md). |
| **Practice** | The patients and consultations of a general practice. See [General practice](medecins/index.md). |
| **WideCare** | The field app of the staff, on a phone or a tablet. See [WideCare app](soins-mobile/index.md). |
| **WideCare AI** | Questions, dictated records, documents to file and checks in your data. See [WideCare AI assistant](assistant/index.md). |

Odoo's general apps — **Discuss**, **Calendar**, **Documents**, **Contacts** —
come after them. Depending on your role (administrative, caregiver, kitchen,
technical…), you only see the apps that concern you: see [Users and access
rights](configuration/utilisateurs-droits.md). You can rearrange your own
grid: the order above is only the default.

:::{admonition} In Belgium
:class: rh-country rh-country-be

The grid also shows the Belgian apps: **Forfait** (the institutional
allowance), **eHealth** (the exchanges with the mutualities), the **Health
Directory** and the **Day care centre**. See [Belgium](belgique/index.md).
:::

## Where to start, by job

Read the pages of your job in this order:

| Your job | Start with | Then |
|---|---|---|
| **Care assistant** | [WideCare app](soins-mobile/index.md) | [Tasks](soins-mobile/soins.md), [Observations](soins-mobile/notes.md), [Meals](soins-mobile/repas.md) |
| **Nurse** | [The care dashboard](soins/tableau-de-bord.md) | [Care plans](soins/plans-de-soins.md), [Treatments](medicaments/traitements.md), [Medication round](soins-mobile/tour-medicaments.md) |
| **Head nurse** | [Care](soins/index.md) | [Geriatric assessments](residents/evaluations.md), [Multidisciplinary meetings](soins/reunion-pluridisciplinaire.md), [Staff planning](planning/index.md) |
| **Physician** | [Coordinating and external physicians](soins/medecins-coordinateur-externe.md) | [Prescriptions](soins/prescriptions.md), [Treatments](medicaments/traitements.md) |
| **Admissions and administration** | [Admissions](admissions/index.md) | [Manage a resident](residents/gerer-un-resident.md), [The move-in procedure](residents/procedure-emmenagement.md) |
| **Billing** | [Billing](facturation/index.md) | [Billing a month, step by step](facturation/facturer-un-mois.md), [Month-end checklist](facturation/checklist-fin-de-mois.md) |
| **Kitchen** | [Meals](repas/index.md) | [Menus, diets and allergies](repas/menus-regimes.md), [The meal round](repas/distribution.md) |
| **Housekeeping and technical staff** | [Room housekeeping](residents/entretien-chambres.md) | [Staff tasks](residents/taches.md), [Technical interventions](interventions/index.md) |
| **Management** | [Put the house into service](configuration/mise-en-route.md) | [Users and access rights](configuration/utilisateurs-droits.md), [Quality](qualite/index.md) |

## The dashboards

The **Nursing Care**, **Billing** and **Meals** apps open on a dashboard, laid
out like the home screen of a phone:

- each **tile** is a door: it opens the list or the screen its menu opens;
- a tile carries a **badge** only when a number calls for an action — no badge
  means nothing is waiting;
- in Meals, the **To do now** section gathers what must be handled today;
- click the **star** of a tile to keep it at the top, in **Favourites**;
- drag a tile to move it within its section; the **reset** button puts the cards
  back the way the house arranged them;
- the **side panel** (the sliders button next to the title) holds short lists —
  in Nursing Care the residents to keep an eye on, today's agenda and the
  residents you opened recently, in Billing the last months and the month's
  arrivals and departures, in Meals the coming days — and, on some dashboards,
  shortcuts;
- the **New** button creates what the dashboard is about (an observation, a
  fall, a menu…).

Where the dashboard follows the sectors of the house, choose a sector in the side
panel to narrow it; **The whole house** shows everything.

Each user's favourites and order are their own: arranging your dashboard
changes nothing for your colleagues.

![The care dashboard, with an arrow to each block: the sector, the day, the New button, the residents to keep an eye on, the agenda, the Medicines and Care Plans cards, the tiles](assets/screenshots/soins/tableau-de-bord-vue.webp)

:::{admonition} In Belgium
:class: rh-country rh-country-be

The Billing dashboard also shows the Belgian steps of the month: the MDA
checks, the eAgreement requests and the eFact cockpit. See [Billing a month in
Belgium](belgique/facturation.md).
:::

## The guided tours

Guided tours walk you through a flow on the real screens: a bubble points at the
field or the button to use, and waits for you to act.

| Tour | Where it starts |
|---|---|
| **Admission request** | The **Admissions** app: create a request, plan the visit, admit. |
| **Stay and resident record** | The **Nursing Home** app: the stay, its states, the room change, the departure. |
| **Monthly billing** | The **Billing** app: a billing period from start to finish. |

Each tour is offered to whoever sees its app. It starts by itself at sign-in
the first time, and stays available afterwards from the **?** menu at the top of
the screen, where a tick shows the tours already followed.

:::{tip}
At the end of the admission tour, **Delete the practice** archives the request,
the person and the visit created while practising: nothing is left behind.
:::

### Turning the tours on

The tours are **off by default**. A manager switches them on in **Nursing Home →
Configuration → General → Settings**, block **Guided tours**:

- tick **Guided tours** — switched off, no tour appears for anyone, the **?**
  menu included;
- **Replay for everyone** makes every user follow the tours again at their next
  sign-in.

Each user also has their own switch: in your preferences (your avatar, top
right), **Guided tours** starts the tours at sign-in or not, and **Replay the
tours** starts them again for you alone.

:::{admonition} In Belgium
:class: rh-country rh-country-be

Two more tours are offered: the agreement of the insurer (eAGL) and the day care
centre. See [Belgium](belgique/index.md).
:::

## Finding your way around a screen

- **Menus at the top**: the sections of the app.
- **Breadcrumb** (at the top left): your position; click a level to go back.
- **Search bar**: filters, groupings and favourites of the list; the panel on
  the left of some lists filters by one click (sector, gender…).
- **View switcher** (top right of a list): kanban, list, calendar…
- **Gear / Actions menu**: the additional actions on the open record or on the
  selected lines.
- **Smart buttons** (top right of a record): counters that open the linked
  records — the stays of a room, the tasks of a resident…
- **History** (right-hand column, or below the record on a narrow screen): the
  messages, notes and changes of the record.

### Messages signed WideCareBot

The messages the system writes on its own in the history of a record — a
reminder, an automatic change, a notification — are signed **WideCareBot**, with
the WideCare icon. A house that renamed this bot keeps its own name.

## Adding a sector pack

WideCare is built from **packs**: one per care sector and per country. The
technical administrator adds a pack from the **Apps** app: the **Industries**
filter lists the WideCare sector packs available for the database, and
**Activate** installs one.

:::{note}
The **Apps** app is reserved for the technical administrator. Contact
[WideCare support](support.md) before adding a pack to a live database.
:::

## What's next?

- [Put the house into service](configuration/mise-en-route.md)
- [Users and access rights](configuration/utilisateurs-droits.md)
- [Manage a resident](residents/gerer-un-resident.md)
- [Admissions](admissions/index.md)
- [Configuration](configuration/index.md)
