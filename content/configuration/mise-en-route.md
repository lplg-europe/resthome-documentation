---
modules: [healthcare_base, healthcare_accommodation]
sectors: [mr, csj, rs]
howto_auto: true
---

# Put the house into service

:::{rh-description}
Start a new WideCare database in the right order: the establishment, the rooms, the users, billing, care, meals and the schedule, then the residents and the first month.
:::

:::{rh-faq}
In what order should I set up WideCare?
: The establishment first, then the sectors and rooms, the users, the billing settings, care, meals and the schedule. The residents come last: their record relies on all the rest.

Do I have to set everything up before the first resident?
: No. The establishment, the rooms and the users are enough to record a resident and their stay. Set up billing before the first billing period, and care before the first care plan.

How do I enter the residents who already live in the house?
: Create their record, then open their room and click Assign Resident with their admission date: the stay is created, already active. The admission pipeline is for the people who still have to come.

Can I practise without touching the real data?
: Yes, on a test database: load the demonstration data there, never on the database of the house.
:::

A new database is empty. This page gives the order in which to fill it: each
step uses what the one before it created. Each step links to the page that
explains it in full.

:::{admonition} In a day care centre
:class: rh-sector rh-sector-csj

The day care centre has its own set-up, with the day places and the rates of the
day: follow [Setting up a day care
centre](../belgique/centre-de-jour/configuration.md), then come back here for
the users, care, meals and the schedule.
:::

:::{admonition} In a serviced residence
:class: rh-sector rh-sector-rs

A residence has units and contracts instead of rooms and stays: follow
[Residences and units](../residences-services/residences-logements.md) and
[Regimes](../residences-services/regimes.md) for steps 2 and 8, and [Billing a
residence](../residences-services/facturation.md) for step 9.
:::

## 1. Describe the establishment

In **Settings → Users & Companies → Companies**, open your company and fill in
its name, its address, its phone number and its **logo**: they appear on the
invoices and the documents.

A group with several houses creates one company per house: the residents, the
rooms and the billing of each stay apart.

:::{admonition} In Belgium
:class: rh-country rh-country-be

Record the **INAMI number** and the **approvals** next: the approved beds decide
which sectors an admission may offer. See
[Belgian settings](../belgique/reglages.md).
:::

## 2. Create the sectors, the room types and the rooms

In **Nursing Home → Configuration → Rooms**:

1. create the **Sectors / Floors**: they serve to group the rooms, share out the
   care and limit what each carer sees;
2. create the **Room Types**, one per price, with their **Daily Rate**.

Then create the rooms in one go with **Generate Rooms**. See
[Rooms and occupancy](../residents/chambres.md).

## 3. Give everyone their access

Create the staff records and the users, with a level, roles and, for the care
assistants, their sectors. See [Users and access
rights](utilisateurs-droits.md).

Do it before the settings of care, meals and the schedule: each service can
then set up its own app.

## 4. Set up billing

- the journals and the billing options: [Billing settings](reglages-facturation.md);
- what is billed on top of the accommodation:
  [Supplements](../facturation/supplements.md);
- when each resident is billed, in advance or in arrears:
  [Invoice type](../facturation/type-de-facture.md).

:::{admonition} In Belgium
:class: rh-country rh-country-be

Check the **INAMI Rates** and the list of mutualities, then add the eHealth
certificate without waiting: the insurability check, the agreements and eFact
all rely on it. See [Belgian settings](../belgique/reglages.md) and [eHealth and
eFact settings](../belgique/reglages-ehealth.md).
:::

## 5. Set up care

- the moments of the day, the care catalogue and the templates:
  [Care configuration](../soins/configuration-soins.md);
- the medicines of the house: [The medicine catalogue](../medicaments/catalogue.md).

## 6. Set up meals

The meal types, the diets and the textures come first, then the dishes and the
menus. See [Meal and nutrition settings](reglages-repas.md) and
[Menus, diets and allergies](../repas/menus-regimes.md).

## 7. Set up the schedule

The roles to plan, the periods of the day and the breaks. See
[Configure the planning](../planning/configuration.md).

## 8. Enter the residents

For the people who **already live** in the house:

1. create their record — see [Manage a resident](../residents/gerer-un-resident.md);
2. open their room, click **Assign Resident** and enter their admission date:
   the stay is created, already **Active**.

For the people who **still have to come**, start from a request: see
[Admissions](../admissions/index.md).

Then fill in what the services need from the first day: the contact persons, the
allergies, the diet, the treatments and the care plan.

## 9. Start, then bill the first month

- Install the [WideCare app](../soins-mobile/index.md) on the phones and tablets
  of the team.
- Turn on the **guided tours** while the team is learning: see
  [General settings](reglages-generaux.md).
- Compare the occupancy of the rooms with the real one: a missing stay is a
  resident who is not billed.
- At the end of the month, follow [Billing a month, step by
  step](../facturation/facturer-un-mois.md).

## What's next

- [Users and access rights](utilisateurs-droits.md)
- [Getting started](../premiers-pas.md)
- [Configuration](index.md)
