---
modules: [resthome_meal, resthome_meal_supplements]
sectors: [mr, csj, rs]
---

# Meals

:::{rh-description}
The WideCare Meals application: menus, dishes, diets, textures, the meal round, nutritional follow-up, hydration, family portal and public menu.
:::

:::{rh-faq}
Who can use the Meals application?
: Every WideCare user can open it. The **Kitchen Staff** role gives access to diets, allergies, menus and dishes without opening the medical record.

Where do I start every day?
: On the **Dashboard**. **To do now** lists the menus still missing today and tomorrow (**Create** adds them), the menus to confirm and the plates that need a hand. Fill in the dishes of each menu, then confirm it: the confirmation lays a place for every resident served at that meal.

Can carers record the meal round on a phone?
: Yes. The care app has a **Meals** screen and a **Hydration** screen: see [Meals and drinks in the care app](app-soins.md).
:::

:::{toctree}
:hidden:

menus-regimes
plats
textures
distribution
app-soins
suivi-nutritionnel
portail-familles
:::

The **Meals** application organises the home's catering: the **menus** of each
day, the **dishes** and their nutritional values, the **diets**, **allergies**
and **textures** of each resident, the **meal round**, the **nutritional
follow-up** and **hydration**, through to the **family portal** and the menu
displayed in the dining room.

## The dashboard

**Meals → Dashboard** is the home page of the app, built like the Nursing Care
and Billing dashboards (see [Getting started](../premiers-pas.md)). It shows the
kitchen of the home you are working in.

![Meals dashboard: one column per meal type, with the progress of the service, the dietary alerts and the action buttons](../assets/screenshots/repas/01-tableau-de-bord.png)

<!-- screenshot to update: this image shows the old dashboard of menu cards, removed; take the new one (Menus and Distribution buttons, New, Today's service, Nutrition follow-up, To do now, Today and Follow-up tiles) -->

### At the top of the page

- **Menus** — this week's menus, day by day.
- **Distribution** — today's round; its badge counts the places still to serve.
- **New** — a new **Menu**, **Dish** or **Drink**.
- The gear opens the meal settings, for managers.

### Today's service

One line per meal of the day whose places are laid: the plates served or
refused out of the places expected (an absent resident is not expected). The
figure turns green when every plate is dealt with, and orange when plates are
still to serve more than an hour after the meal's **Default Time**. Click a meal
to open its round.

### Nutrition follow-up

What the kitchen keeps an eye on. A line shows only when it counts someone, and
opens the residents or the plates behind it:

| Line | What it counts |
| --- | --- |
| **Undernutrition risk** | The residents in the **Re-screen (MNA)** or **Undernutrition** status. |
| **Intake below target** | The residents with a **Nutrition Deficit**: energy or protein coverage below the threshold. |
| **Drinking below target** | The residents with a **Hydration Deficit**: fluid coverage below the threshold. |
| **Amounts eaten to note** | The plates served to a resident followed for nutrition, still without an amount eaten. |

See [Nutritional monitoring and undernutrition](suivi-nutritionnel.md).

### To do now

One line per thing that calls for a hand, the menus first:

| Line | Button |
| --- | --- |
| **No menu yet today** or **No menu yet tomorrow**, with the meals missing | **Create** creates one menu per missing meal type and opens the day's menus. |
| The menus of today or tomorrow still to confirm, one line per day | **Open** lists the day's menus, to fill in their dishes and confirm them. |
| The confirmed menus without dishes: their plates raise no allergy check and count no intake | **Open** |
| Today's plates not suited to the resident's diet (a critical alert), not served yet | **Review** |
| The places of past days still open | **Review**, then mark each one served, refused or absent: the intake follow-up reads them. |

### Tiles and side panel

- **Today** — **Meal Services**, **Dietary Alerts** (its badge counts the
  critical alerts on plates still to serve today) and **Hydration**.
- **Follow-up** — **Meal Analysis**.

The button on the left of the title opens the side panel. **The coming days**
gives, for today and the six days after, whether the menus exist, have their
dishes and are confirmed (**Ready**). The **Shortcuts** open the catalogues:
**Dishes**, **Dish Categories**, **Dietary Regimes**, **Textures**,
**Allergies** and **Meal Types**.

## What the application covers

- **Menus, diets and allergies** — one menu per meal and per day, the diets and
  allergies of each resident, and the dietary alerts.
  [→ Menus, diets and allergies](menus-regimes.md)
- **Dishes** — the dish catalogue, ingredients and nutritional values.
  [→ Dishes and nutritional values](plats.md)
- **Textures** — the IDDSI textures for residents with swallowing difficulties.
  [→ Food textures (IDDSI)](textures.md)
- **The meal round** — who is served, where, and how much they ate.
  [→ The meal round](distribution.md) ·
  [→ Meals and drinks in the care app](app-soins.md)
- **Nutritional follow-up** — undernutrition screening, targets, intake and
  hydration. [→ Nutritional monitoring and undernutrition](suivi-nutritionnel.md)
- **Families and dining room** — the family portal, the public menu, the
  printable menu and the kiosk. [→ Family portal and public menu](portail-familles.md)

## Main menus

- **Dashboard** — the day's service, the nutrition follow-up and what to do
  now.
- **Operations** — **Menus**, **Meal Services**, **Distribution**, **Dietary
  Alerts**, **Hydration**.
- **Catalog** — **Dishes**, **Dish Categories**, **Products**.
- **Reporting** — **Meal Analysis**: the places by meal type and by outcome
  (served, refused, absent…), over the last 30 days by default, as a pivot
  table, a graph or a list.
- **Supplements** — a shortcut to the Supplements application, shown only when
  that application is installed and only to administrative users.
- **Configuration** — **Settings**, **Dietary Regimes**, **Textures**,
  **Allergies**, **Meal Types**.

:::{admonition} A kitchen role
:class: note

The **Kitchen Staff** role lets you entrust the menus, dishes, diets and
allergies to the kitchen team, without opening the medical record to them.
:::

## Going further

- [Menus, diets and allergies](menus-regimes.md)
- [The meal round](distribution.md)
- [Nutritional monitoring and undernutrition](suivi-nutritionnel.md)
- [Meal and nutrition settings](../configuration/reglages-repas.md)
- [Supplements application](../facturation/application-supplements.md)
