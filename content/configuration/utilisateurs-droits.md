---
modules: [healthcare_base, healthcare_accommodation, healthcare_planning, healthcare_mobile]
sectors: [mr, csj, rs]
---

# Users and access rights

:::{rh-description}
Create a WideCare user, choose the access level and the roles, limit a care assistant or a nurse to their sectors, and close the access of someone who leaves.
:::

:::{rh-faq}
Why does a new care assistant see no resident?
: Their staff record has no sector. A care assistant only sees the residents of the sectors ticked on their staff record, in the Nursing Home tab. Give them at least one.

What is the difference between the access level and the role?
: The level says how far a person goes in the house: use it, manage it or administer it. The role says what their job is, and opens the apps of that job. A nurse has the role Nurse and the level User.

Does the role of the staff record give access rights?
: No. The role on the staff record drives the schedule and the documents. The access rights come only from the user.

How do I close the access of someone who leaves?
: Archive their user. They can no longer sign in, and everything they recorded keeps their name.
:::

Each person who opens WideCare has their own **user**: what they record carries
their name. Creating users takes Odoo's **Access Rights**, held by whoever
administers the database. The user holds the **access rights**; the **staff record** of the
same person holds their **sectors** and their role in the schedule.

## Create a user

1. Open **Settings → Users & Companies → Users** and click **New**.
2. Fill in the **name** and the **e-mail address**, which is also the login.
3. In the **Access Rights** tab, choose the level and the roles (see below).
4. In the **Preferences** tab, choose the language. Tick **Open the WideCare app
   at login** for someone who works on a phone or a tablet.
5. Save. The person receives an e-mail with a link to choose their password.

While the person has not signed in yet, **Send an Invitation Email** at the top
of the user sends the link again.

:::{admonition} One person, one user
:class: warning

Never share a user between colleagues: a dose given, a care done or an
observation is signed with the name of the user who recorded it.
:::

## The role of Odoo

The **Role** at the top of the **Access Rights** tab is Odoo's own. Leave it on
**User**: **Administrator** opens the technical settings of the whole database.
On a space hosted by WideCare, that level is kept for WideCare support.

## The access level

In the **Access Rights** tab, under **Nursing Home**, the **Access Level** says
how far the person goes:

| Level | For whom | What it opens |
| --- | --- | --- |
| **No Access** | An external physician, an accountant | Nothing of the house by itself. |
| **User** | Everyone who works in the house | The **Nursing Home**, **Meals** and **Supplements** apps, and the WideCare app. The roles add the rest. |
| **Manager** | Whoever runs a service | Also **Billing**, **Nursing Care** and **Care Tasks**, every resident, and the **Configuration** menus. |
| **Administrator** | The management | Everything: also **Admissions**, and the rights of a head nurse and of the coordinating physician. |

The **Billing** app opens from the **Manager** level, and with the
**Administrative Staff** role.

## The roles

Under **Roles**, tick what the person does. Several roles add up.

| Role | What it adds |
| --- | --- |
| **Nursing Assistant** | **Nursing Care** and **Care Tasks**, for the residents of their sectors. |
| **Nurse** | The same, with the medicines and the care plans, and **Admissions**. |
| **Head Nurse** | The same, for every sector. |
| **Coordinating Physician** | Every resident and every care app. |
| **External Physician** | Their own patients only: see [Coordinating and external physicians](../soins/medecins-coordinateur-externe.md). |
| **Kitchen Staff** | The dishes, the menus, the diets and the textures in **Meals**. No medical data. |
| **Administrative Staff** | **Admissions**, **Billing** with the resident invoices, and the **Accommodation** menu: rooms, housekeeping and stays. |
| **Maintenance Staff** | The **Accommodation** menu: the rooms and their housekeeping. |
| **Activities Staff** | No more than the level **User**. |
| **Service Provider** | An outside hairdresser, pedicurist…: records the supplements of their own services, and nothing else. |
| **Director** | The same as **Administrator**, with the resident invoices and the **Activity Log**. |

Ticking a role of the house gives the level **User** at the same time; the
**External Physician** is not one, and keeps **No Access**.

Some apps have their own line in the same tab: the **Staff planning** level is
described in [Staff planning](../planning/index.md).

![The Access Rights tab of a user: the access level of the house, then the roles ticked](../assets/screenshots/configuration/utilisateur-droits.webp)

## The sectors of a care assistant or a nurse

The sectors are set on the staff record, not on the user:

1. In the **Employees** app, open the staff record. Its user is in the **Settings**
   tab, under **User**.
2. In the **Nursing Home** tab, under **Sectors**, fill in **Assigned
   Sectors**.

![The Nursing Home tab of a staff record: the assigned sectors](../assets/screenshots/configuration/employe-secteurs.webp)

| Who | Without a sector | With sectors |
| --- | --- | --- |
| Care assistant | Sees no resident who has a room | Sees the residents of their sectors |
| Nurse | Sees every resident | Sees the residents of their sectors |
| Head nurse, coordinating physician, manager | Sees every resident | Sees every resident |

:::{tip}
Give a floating care assistant all the sectors where they may work: they see
the residents as soon as it is saved.
:::

## Check what someone sees

Before the first day of a team, sign in with one user per job and open
their usual screens. When something is missing, check in this order: the user's
roles, the link between the user and the staff record, then the sectors.

## When someone leaves

1. Open the user, then **Actions → Archive**: they can no longer sign in.
2. Archive the staff record too, so that they no longer come up in the schedule.

What they recorded stays, under their name.

## What's next

- [Put the house into service](mise-en-route.md)
- [Coordinating and external physicians](../soins/medecins-coordinateur-externe.md)
- [Staff planning](../planning/index.md)
- [WideCare app](../soins-mobile/index.md)
