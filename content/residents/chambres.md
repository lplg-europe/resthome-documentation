---
howto_auto: true
modules: [healthcare_accommodation]
sectors: [mr]
---

# Rooms and occupancy

:::{rh-description}
Track the occupancy of a nursing home's rooms with WideCare: the board by status, the room record, maintenance and reservation, assigning a resident, generating the rooms of a new home and configuring room types, sectors and equipment.
:::

:::{rh-faq}
Where is the room occupancy board in WideCare?
: In **Nursing Home → Accommodation → Rooms**. Rooms are shown as a kanban, grouped by status: Available, Occupied, Under Maintenance and Reserved.

What does the colored badge on each room mean?
: It shows the occupancy "occupied / capacity" (for example 1/2) and its color reflects the status: green for Available, blue for Occupied, orange for Under Maintenance, cyan for Reserved. A two-bed room with only one bed taken reads Occupied, and its free bed is still offered.

How do I make a room unavailable for works?
: On the room record, click **Set Maintenance** (or **Set Reserved**). The room is then excluded from the assignable rooms. **Set Automatic** puts it back to the automatic status.

How do I create all the rooms of a new home at once?
: In the Rooms screen, open the gear menu and choose **Generate Rooms**: give the number of floors, the rooms per floor and the room type, and WideCare creates them, numbered by floor.

How do I assign a resident directly from a room?
: Open an available room and click **Assign Resident**. Choose the resident and the admission date: WideCare creates the stay, already **Active**, on that room.

Is the daily rate displayed the care allowance paid by the health insurer?
: No. It is the accommodation price (the room), a value specific to your facility, set on the room type. The care allowance follows the country's rules and the resident's dependency category, not the room.
:::

The **Rooms** screen gives a real-time view of the facility's **occupancy**:
which rooms are free, occupied, reserved or under maintenance, how many beds
remain, which free up soon, and at what rate. From a room, you can also
**assign a resident** directly.

You'll find it in **Nursing Home → Accommodation → Rooms**.

The **Accommodation** menu is shown to administrative staff, managers,
cleaning staff and maintenance staff. Nurses and care assistants do not see it:
they read a resident's room on their record, and their tasks in the field app.

## The occupancy board

On opening, the rooms are shown as a **kanban**, grouped by **status**:
**Available**, **Occupied**, **Under Maintenance** and **Reserved**. At a glance,
you can see where space remains.

Each room card shows:

- the room **number**;
- an **occupancy badge** "occupied / capacity" (for example 1/1 or 1/2), coloured
  by status — green (Available), blue (Occupied), orange (Under Maintenance),
  cyan (Reserved);
- the **room type**;
- the **resident(s) present**, if any;
- the **daily accommodation rate**.

![The rooms grouped by status: the number of residents out of the capacity of each room, who is in it, and its daily rate](../assets/screenshots/residents/chambres-tableau.webp)

:::{admonition} The occupancy / capacity badge
:class: note

A capacity-2 room with only one bed taken shows **1/2** and reads **Occupied**,
but its free bed is still offered: **Assign Resident** stays on its record and
the room lists of the admission and the room change propose it. A bed counts as taken from the moment its stay is **Confirmed**, before
the resident arrives.
:::

### Beds A, B… in a shared room

In a room of several beds, the stay says which **Bed** the resident holds. The
first free bed is proposed at the admission, by **Assign Resident** and by
**Change Room**; choose another one if needed. Two stays never hold the same bed
at the same time, and the lists show the room with its bed.

### Kanban, list or form

In the top right, switch from the **kanban** to the **list** (number, floor,
sector, type, capacity, occupancy, planned departure, rate, equipment, status)
or the **form**.

### Filtering and grouping

The search bar offers quick **filters**: **Active (not maintenance)** — applied
on opening: remove it to see the rooms under maintenance —, **Available**, **Occupied**, **Maintenance**, **Reserved** and
**Frees up (date known)**. Group the rooms by **State**, **Floor**, **Type**,
**Sector** or **Planned Departure**, and search by number, floor, building,
sector or planned departure.

:::{tip}
**Frees up (date known)** answers the question of a waiting list: which rooms
free up, and when. See [The waiting list](../admissions/liste-attente.md).
:::

## The room record

Click a card to open the **room record**. At the top, the **status bar** shows
the current state, and **ribbons** flag a room as **Maintenance** or
**Reserved**. The **Tasks** smart button opens the open tasks of the room
(preparation, cleaning) — see [Staff tasks](taches.md).

| Field | Purpose |
| --- | --- |
| **Room Number** | Unique identifier of the room. |
| **Room Type** | Determines the **daily rate** and the default capacity. |
| **Floor** / **Building** | Physical location. |
| **Sector** | Sector or floor of the facility; used for grouping, the dashboards and access rights. |
| **Capacity** | Number of beds in the room. |
| **Current Occupancy** | Number of occupied beds (computed). |
| **Planned Departure** | The day a bed actually frees up, when a departure or a room change is planned. |
| **Daily Rate** | Accommodation price, taken from the room type. |
| **Billing Product** | Product linked to the room type (read-only; the **Product** smart button opens it). |

:::{admonition} The daily rate is not the care allowance
:class: info

The **daily rate** is the **accommodation price** (the room), a value **specific
to your facility**, set on the **room type**. It is distinct from the **care
allowance paid by the health insurer**, which follows the country's rules and the
resident's dependency category — not the room.
:::

:::{admonition} In Belgium
:class: rh-country rh-country-be

The care allowance is the INAMI dependency allowance: it is declared with the
resident's Katz category — see [The INAMI package](../belgique/forfait-inami.md).
How many days each room and sector was occupied, or empty, over a period is in
**Occupancy Analysis** — see [Management reports](../belgique/rapports-gestion.md).
:::

### Equipment

The **Equipment** section lists, as tags, what the room provides (television,
private bathroom, medical bed, nurse call…). **Additional Equipment Notes** adds
a free-text detail. The equipment catalogue is the same one the [condition
report](etat-des-lieux.md) uses.

### Current occupancy and history

Three tabs complete the record:

- **Current Occupancy** — the residents present in the room (name, resident code,
  age).
- **Stay History** — all stays that involved this room, with the resident, the
  start and end dates, and the status (**Draft**, **Confirmed**, **Active**,
  **Ended**, **Cancelled**).
- **Notes** — free internal notes about the room.

## Changing a room's status

The **Available / Occupied** status is computed from occupancy. You can,
however, **force** a status from the record header:

- **Set Maintenance** — the room switches to **Under Maintenance** (works, deep
  cleaning, breakdown…) and is no longer offered for assignment.
- **Set Reserved** — the room becomes **Reserved** and drops out of the available
  rooms. An empty room whose beds are all kept by scheduled room changes reads
  **Reserved** by itself: cancel the scheduled change on the stay to free it.
- **Set Automatic** — cancels the manual override: the status is again
  **computed** from occupancy.

:::{admonition} Maintenance and Reserved block assignment
:class: warning

As long as a room is **Under Maintenance** or **Reserved**, the **Assign
Resident** button is hidden and the room does **not** appear in the room lists
of the admission or the room change. Click **Set Automatic** to make it
assignable again.
:::

```mermaid
graph LR
  A[Available] -->|a resident assigned| B[Occupied]
  B -->|all beds freed| A
  A -->|Set Maintenance| C[Under Maintenance]
  A -->|Set Reserved| D[Reserved]
  C -->|Set Automatic| A
  D -->|Set Automatic| A
```

## Assigning a resident from the room

You can open a stay directly from a free room, without going through the admission
pipeline:

1. Open the record of a room with a free bed (neither full, nor under maintenance,
   nor reserved — otherwise the button does not appear).
2. Click **Assign Resident**.
3. In the wizard, choose the **Resident** (only residents are offered).
4. Check the **Admission Date** (today by default) and, if needed, the **Planned
   End Date**.
5. The **Daily Rate** is taken from the room; fill in **Invoice To** if the
   invoice must be addressed to a third party (a relative, a public welfare
   body).
6. Optionally add an **Admission Reason**, then click **Assign Resident**.

WideCare creates the **stay** on this room, already **Active**, and brings you
back to the room record.

![The Assign Resident window: the resident, the admission date, the daily rate of the room, whom to invoice, and the Assign Resident button](../assets/screenshots/residents/chambres-affecter.webp)

### When the resident is already housed

If the chosen resident **already occupies a room** of the same sector, the
window shows their current room and asks for the **Change date**, and the button
becomes **Change Room**. It is a room change, as from the stay: the price
follows the room, and a date to come is only scheduled — see
[Room change and transfer](changement-chambre.md).

For a room of another sector, the button is **Transfer Resident**: the resident
changes sector. Where the country regulates sectors, the **Internal Transfer**
window opens; elsewhere, the old stay ends and a new one opens.

## Generating the rooms of a new home

On a new database, lay out every room in one go:

1. Open **Nursing Home → Accommodation → Rooms**.
2. Open the **gear** menu next to the title and choose **Generate Rooms**.
3. Fill in:
   - **Building** and **Number Prefix** (optional);
   - **Floors**, **First Floor** and **Rooms per Floor**;
   - the **Room Type** of the rooms;
   - **One Sector per Floor**, to create a sector for each floor.
4. Check the **Numbering** preview (001, 101, 214…), then click **Generate**.

Existing room numbers are left untouched: rename or adjust the generated rooms
afterwards. **Generate Rooms** is offered to managers, on a computer screen.

## Configuring room types, sectors and equipment

The room structure is prepared in **Nursing Home → Configuration → Rooms**:

- **Sectors / Floors** — the wings or floors of the house (**Name**, **Code**,
  **Color**), with their rooms and the number of residents.
- **Room Types** — each type (single, double…) with its **Code**, its
  **Billing Product**, its **Daily Rate**, its **Default Capacity** and, for a
  place used during the day only, **Day Place**. A room's rate derives from its
  type: one type per price.
- **Room Equipment** — the catalogue of equipment (**Name**, **Category**:
  Comfort, Medical, Technology, Outdoor, Other), which you then tick on each
  room.

The default capacity of a new room is set in the settings — see
[Configuration](../configuration/index.md).

## Key takeaways

- The occupancy board lives in **Nursing Home → Accommodation → Rooms**, as a
  **kanban grouped by status**.
- A shared room reads **Occupied** from its first resident, and its free bed is
  still offered; a bed counts as
  taken from the **Confirmed** stay.
- **Set Maintenance** / **Set Reserved** force a status; **Set Automatic**
  restores it.
- **Frees up (date known)** shows the rooms that free up on a known date.
- **Assign Resident** creates an active stay; for an already-housed resident it
  becomes a **room change**, or a **transfer** when the room is of another sector.
- **Generate Rooms** lays out a new home in one go.

## Going further

- [Manage a resident](gerer-un-resident.md)
- [Room change and transfer](changement-chambre.md)
- [Room housekeeping](entretien-chambres.md)
- [Technical interventions](../interventions/index.md) — the **Interventions** button of the room lists its interventions.
- [The waiting list](../admissions/liste-attente.md)
- [Configuration](../configuration/index.md)
