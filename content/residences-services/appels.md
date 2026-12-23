---
howto_auto: true
modules: [serviced_living_call]
sectors: [rs]
---

# Calls and duty rota

:::{rh-description}
Keep the call register of a serviced residence: when a resident called, why, who answered, how fast and what came of it, with the duty rota that says who answers.
:::

:::{rh-faq}
Where is the call register?
: In **Serviced Living → Emergency calls**. Each call keeps when it came, who answered, the delay in minutes and what came of it.

Is the call system connected?
: No. Calls are entered by hand, at the desk or from the phone of whoever is on duty.

Why can I not close a call?
: **Close** shows only once the call is answered. When the regime keeps a call register, the follow-up must be written too.

Who is proposed as the person on duty?
: The person whose shift in the **Duty rota** covers the moment of the call: a shift of the residence before a shift of the whole house. Without a rota, the person who presses **Answered now** or **On site now** is recorded.

How do I take a call from my phone?
: In the WideCare app, tap **+**, then **New call**. The **Serviced living residence** screen, in **Apps**, lists the open calls.
:::

Some regimes ask the residence to keep a **register of calls for help**: the day,
the hour, the delay before an answer and what came of it. The **Emergency
calls** menu is that register, and the **Duty rota** says who answers. It is
the house's [emergency call register](../residents/appels-urgence.md), kept
residence by residence: the alert to the person on duty, the time to arrive and
who sees which call are described there.

:::{admonition} A separate module
:class: note

The **Emergency calls**, **Requests** and **Duty rota** menus appear once the
calls and requests module of the Serviced Living application is installed.
:::

## 1. Plan the duty rota

In **Serviced Living → Registers → Duty rota**, add one line per shift:
**Residence**, **On duty**, **From**, **Until** and a **Note**. A shift of the
whole house, kept in **Nursing Home → Emergency calls → Duty rota**
(**Healthcare → Emergency calls → Duty rota** without a nursing home), also
covers the residence when none of its own does.

The residence form then shows **On duty now**. When the residence keeps a rota
and nobody's shift covers the present moment, it warns: *Nobody is on duty right
now.*

## 2. Record a call

In **Serviced Living → Emergency calls**, click **New**:

- **Resident**, **Residence** and **Room**;
- **Nature** — **Help**, **Health**, **Technical**, **Companionship**, **False
  alarm** or **Other**;
- **Called at** — now by default;
- **On duty** — proposed from the duty rota.

## 3. Answer and close

1. Click **Answered now** when someone answers. **Answered at** is filled in and
   the **Delay (minutes)** is worked out.
2. Click **On site now** when someone reaches the resident. **On site at** is
   filled in and the **Time to arrive (minutes)** is worked out.
3. Write the **Follow-up**: what was done, who was told.
4. Click **Close**. The call becomes **Closed**; **Reopen** puts it back to
   **Open**.

![An emergency call: its nature, who was on duty, when it was answered, the delay, and what was done](../assets/screenshots/residences-services/appel-fiche.webp)

:::{admonition} When the regime keeps a register
:class: warning

When the regime ticks **Call register required**, a call cannot be closed
without its answer time and its follow-up. The message names the calls still
incomplete.
:::

## Reading the register

The register reads as the house's — see [Emergency
calls](../residents/appels-urgence.md) — with a **Residence** grouping. The
residence's **Open calls** button counts the calls still open there and opens
all its calls.

## Going further

- [Emergency calls](../residents/appels-urgence.md)
- [Service requests](demandes.md)
- [The serviced living residence in the app](app-terrain.md)
- [Regimes](regimes.md)
