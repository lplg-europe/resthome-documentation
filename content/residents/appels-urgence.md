---
howto_auto: true
modules: [healthcare_emergency_call]
sectors: [mr, rs]
---

# Emergency calls

:::{rh-description}
Keep the emergency call register of the house in WideCare: when a resident called, why, who answered, how fast someone was on site and what came of it, with the duty rota that says who answers.
:::

:::{rh-faq}
Where is the call register?
: In **Nursing Home → Emergency calls → Calls**. Each call keeps when it came, who answered, how long it took to answer and to be on site, and what came of it.

Is the call system connected?
: No. Calls are entered by hand.

Who is proposed as the person on duty?
: The person whose shift in the **Duty rota** covers the moment of the call, the most precise shift first: a shift of the call's sector before a shift of the whole house. Without a shift, the person who presses **Answered now** or **On site now** is recorded.

Who is alerted of a new call?
: The person on duty, when the call is less than 30 minutes old, unanswered, and recorded by someone else. The alert names the room, never the resident.

Can I record a call from my phone?
: Only the calls of a serviced residence, in the WideCare app: see [Calls and duty rota](../residences-services/appels.md). The other calls are recorded in the back office.
:::

A resident pulls the cord, presses the call button or phones the desk: the
**emergency call register** keeps one line per call — when it came, what for,
who answered, how fast someone was on site and what came of it. The **Duty
rota** says who answers, for the whole house or one sector at a time.

:::{admonition} A separate module
:class: note

The **Emergency calls** menu of the **Nursing Home** app appears once the
emergency calls module is installed. A serviced residence gets it with its
calls and requests — in the **Healthcare** app when there is no nursing home:
see [Calls and duty rota](../residences-services/appels.md).
:::

## 1. Plan the duty rota

In **Nursing Home → Emergency calls → Duty rota**, add one line per shift:

- **Sector/Floor** — left empty, the shift covers the whole house (**Whole
  house**);
- **On duty** — the person who answers;
- **From** and **Until** — the shift; **Hours** is worked out;
- **Note**, if useful.

When two shifts cover the same moment, the most precise one is proposed: the
shift of the call's sector before the shift of the whole house. The head nurse
and the managers keep the rota.

## 2. Record a call

In **Nursing Home → Emergency calls → Calls**, click **New**:

- **Resident** — the **Room** fills in from the room they occupy; choose the
  room alone when the call does not come from a resident;
- **Nature** — **Help**, **Health**, **Technical**, **Companionship**, **False
  alarm** or **Other**;
- **Called at** — now by default;
- **On duty** — proposed from the duty rota.

The call gets its reference and stays **Open**. A call written after the fact
takes its real times: type them in **Called at**, **Answered at** and **On site
at**, and the delays follow.

![An emergency call: the resident, the room and the nature, the person on duty and the times of the answer, the delays worked out from them, and the follow-up](../assets/screenshots/residents/appels-urgence-fiche.webp)

### The alert to the person on duty

When a new call is saved, WideCare alerts the person on duty: a notification
and, when WideCare is open on their screen, a message at the top right with a
button to the call. The alert reads *Emergency call: room* followed by the room,
or *Emergency call* alone for a call without a room — never the resident's name,
because a notification may leave by e-mail.

No alert leaves for a call already answered, for a call more than 30 minutes
old, or when the person on duty recorded the call themselves.

## 3. Answer, go on site and close

1. Click **Answered now** when someone answers. **Answered at** and **Answered
   by** are filled in and the **Delay (minutes)** is worked out. When nobody
   was on duty, the person who answers is recorded **On duty**.
2. Click **On site now** when someone reaches the resident. **On site at** is
   filled in and the **Time to arrive (minutes)** is worked out; a call not
   answered yet is answered at the same moment.
3. Write the **Follow-up**: what was done, who was told.
4. Click **Close**, once the call is answered. The call becomes **Closed** and
   can no longer be changed; **Reopen** puts it back to **Open**.

## Reading the register

The list shows each call with its time, resident, room, nature, the person on
duty, the answer time, the delay, the follow-up and the status; **Sector/Floor**,
**Answered by** and **Time to arrive (minutes)** can be added from the optional
columns. The filters **Open** and **Unanswered**, the **Date** filter, and the
groupings by **Nature**, **On duty**, **Date**, **Resident**, **Sector/Floor**
and **Status** answer the usual questions of an inspection. The graph counts the
calls month by month and by nature; the pivot gives their number and the average
delay.

On the resident's record, the **Emergency calls** button opens their calls as
soon as there is one. A call created from there is already linked to the
resident.

## Who sees what

- The nursing assistants and the nurses see the calls of their sectors (the
  sectors of their employee file), the calls with no sector and the calls of
  their own duty.
- The head nurse, the physicians and the managers see the calls of every
  sector.
- The other roles, such as the kitchen or the cleaning staff, see neither the
  menu nor the calls.
- Only a manager can delete a call.
- The calls of a serviced residence are only seen by the users of the Serviced
  Living app — a nursing home manager is one — and by whoever is on duty for
  them: see [Calls and duty rota](../residences-services/appels.md).

## What's next

- [Calls and duty rota](../residences-services/appels.md) — the register of a serviced residence.
- [Rooms and occupancy](chambres.md)
- [Manage a resident](gerer-un-resident.md)
