---
modules: [l10n_health_be_perdiem_ehealth, l10n_health_be_efact]
sectors: [mr, csj]
---

# Services on hold (eFact waiting list)

:::{rh-description}
The eFact waiting list in WideCare: the services that could not leave with their own month's envoi — awaiting an OA agreement or an MDA answer, removed by hand, refused by the insurer or to credit — and how they leave in the next ordinary envoi.
:::

:::{rh-faq}
Why is there a waiting list for eFact?
: Because an insurer accepts **one envoi per month** from a nursing home. There is no separate batch for a remainder or a credit note any more: a service that cannot leave with its own month waits on the list, then leaves in the next ordinary envoi.

Does a held service lose its dates?
: No. It keeps its own period and its own service dates. The envoi that carries it out later declares the days really served, not the month that carries them.

How does a held service go back to the insurer?
: Once the cause is dealt with, click **Ready for the next envoi**. The next **Generate eFact** puts it in the envoi of the month being generated. Services held for an MDA answer or an OA agreement are released on their own as soon as the answer is in.

I took out a service by mistake: how do I put it back?
: On the waiting list, the arrow **Back into its envoi — undo the removal** puts it back in the envoi it left, as long as that envoi has not been sent. On the envoi, the **Removed** button lists the services taken out, each with a button to put it back.

How do I give up on a service for good?
: Select it on the waiting list, then **Actions → Abandon — never claim these**. A reason is asked for. Nothing is deleted: the service stays readable under the **Abandoned** filter, and **Put back on the waiting list** undoes the decision.
:::

A nursing home sends **one envoi per month to each insurer** (OA). A service
that cannot leave with its own month therefore has only one way out: the
**next ordinary envoi**. Until then it waits on the eFact **waiting list**.

There is no separate remainder or credit-note batch any more: held services,
services refused by the insurer and credit notes to send all go through this
list.

## Where to find it

- **eHealth → eFact → To Handle → Services on hold** — the whole list.
- On the billing period, the blue banners (**N service(s) held back**…) and their
  **See them** link — see [Electronic invoicing (eFact)](efact.md).


![Billing period with its blue waiting-list banners, each with a See them link](../../assets/screenshots/efact/attente-bandeaux-periode.webp)

- On an envoi, the **Held back** and **On hold** buttons.
- On the billing dashboard, the **Services on hold** figure of the **Insurer
  billing** card.

The list is grouped by approval and by status. Red rows are **To correct**,
green rows are **Ready for the next envoi**, grey rows are already carried by
an envoi or abandoned.

![Services on hold list grouped by approval and status, with the hold reason, the status badges and the tick that releases a service](../../assets/screenshots/efact/attente-liste.webp)


## Why a service is on hold

The **Hold reason** column says why the service did not leave with its month:

| Reason | What happened |
|---|---|
| **Awaiting the OA agreement** | The insurer has not confirmed the admission yet. Claiming it would invite a **300448** reject. |
| **Awaiting insurability (MDA)** | The insurer answered *"not insured"*, or the MDA has not answered yet. |
| **Removed from the envoi** | Someone took the service out of an envoi by hand. |
| **Rejected by the OA** | The insurer refused the service in its settlement. |
| **Credit note to send** | The service was over-claimed: a credit note (and, where needed, its corrected re-invoice) must leave in the next envoi. |

The **Hold detail** column gives the details: the reject code and wording, or
the reason given by whoever removed the service.

## The statuses

| Status | Meaning |
|---|---|
| **Held** | Waiting for its cause to be dealt with. |
| **To correct** | Refused by the insurer: something must change before it goes back, or it would be refused again. |
| **Ready for the next envoi** | The cause is dealt with. The next **Generate eFact** claims it. |
| **Carried on an envoi** | An envoi was built with it and has not settled it yet. |
| **Abandoned** | It will never be claimed. |

The list opens on **Still waiting**: every service that is held, to correct or
ready, and nothing that already left or was abandoned. The other filters use the
words of the two columns: the statuses (**To correct**, **Held**, **Ready for the
next envoi**, **Carried on an envoi**, **Abandoned**) and the reasons (**Awaiting
the OA agreement**, **Awaiting insurability (MDA)**, **Rejected by the OA**,
**Credit note to send**, **Removed from the envoi**), plus **Risk accepted**.

## Release a service

1. Open the service from **Services on hold**.
2. Click **What is blocking it** to see the cause: the reject, the MDA answer or
   the agreement request.
3. Deal with the cause: get the agreement recorded, re-run the MDA, or fix the
   resident's data.
4. For a service **Rejected by the OA**, fill in the **Corrected claim** block
   (**Corrected claim**, **Corrected days**, **Corrected from**, **Corrected to**)
   when the amount or the days change.
5. Click **Ready for the next envoi**. A credit note and its re-invoice are
   released together.

![Service refused by the insurer with What is blocking it, its hold reason, the Corrected claim block and Ready for the next envoi](../../assets/screenshots/efact/attente-liberer-service.webp)


The next **Generate eFact** puts the service in the envoi of the month being
generated, with its own service dates. On the period, the banner **N service(s)
from an earlier month** shows them joining the envoi.

To release several services at once, select them in the list, then **Actions →
Ready for the next envoi**.

:::{admonition} Released on their own
:class: tip

Services held for an MDA answer or an OA agreement do not wait for you: at the
next generation, WideCare checks the answers again and releases those whose
insurability or agreement is now confirmed.
:::

## The other gestures

On each row of the list:

- **Ready for the next envoi** (tick) — same as the button of the form.
- **Put back on hold** (back arrow) — takes a released service back.
- **Back into its envoi — undo the removal** — for a service removed by hand,
  as long as its envoi has not been sent.
- **Open the envoi carrying it** — for a service **Carried on an envoi**.
- **Blocking document** — opens the reject, or the agreement request.
- **Correct / deal with the cause** — opens the place where the cause is fixed.
- **Dry credit — drop the re-invoice, keep the credit note** — when only the
  credit note must leave, without a corrected re-invoice.

In the **Actions** menu, for a selection:

- **Ready for the next envoi**
- **Hold back the lines**
- **Restore — as if never held**
- **Abandon — never claim these**
- **Put back on the waiting list** (for abandoned services)

## Take a service out of an envoi

As long as an envoi is in **Draft** or **Ready**, an eHealth manager can take a
service out of it:

1. On the envoi's lines, click the red minus **Remove from this envoi (hold)**,
   or select several lines and use **Actions → Remove from envoi (hold)**.
2. In the **Remove services from the envoi** window, choose a **Reason**
   (**Awaiting an OA agreement**, **Data to check before claiming**, **Should
   not be claimed**, **Other reason**) and add a **Detail** for the next person.
3. Click **Remove and hold**.

![Remove services from the envoi window with the reason, the detail and Remove and hold](../../assets/screenshots/efact/attente-retirer-envoi.webp)


The service goes to the waiting list as **Removed from the envoi**. On the
envoi, the **Removed** button lists the services taken out; each row has a
button to put it back in the envoi, and **Actions → Restore to envoi** puts back
a whole selection. The envoi's message must then be generated again.

## Abandon services

When a service will never be paid — the insurer will never agree to these days,
the deadline is gone, or it is not owed after all — select it on the waiting
list, then **Actions → Abandon — never claim these**.

The **Abandon these services** window shows the amount given up and asks for a
**Reason** (**The OA will never agree to these days**, **Too late to claim —
deadline gone**, **Not owed by the OA after all**, **Other**) and a **Detail**.
Click **Abandon**.

Nothing is deleted: the service stays under the **Abandoned** filter, with the
reason, and **Put back on the waiting list** undoes the decision. A credit note
and its re-invoice are always abandoned together.

## Services the insurer refused

When a settlement refuses part of an envoi (state **Partial Reject**), WideCare
puts the refused services on the list as **To correct** as soon as it arrives. On
the envoi, **Put refused services on the waiting list** then closes it, once every
service has been answered. Correct them,
release them, and the next envoi to that insurer claims them again as a
reintroduction referring to the first one.

Details on reading a reject: [eFact rejections](efact-rejets.md).

## Services excluded from eFact

A service taken out of an envoi on purpose can be marked **Excluded from eFact**:
**Generate eFact** will not claim it again. The toggle sits in the resident's
lines on the billing period. Restoring the service, or regenerating the period
from scratch, clears it. The pre-send checks list these services under
**Services excluded from eFact** (severity **Information**) so they are never
forgotten.

## Further reading

- [Electronic invoicing (eFact)](efact.md) — generate, check and send the envois.
- [eFact rejections](efact-rejets.md) — read a reject and decide.
- [Correcting an already-settled sending](efact-corrections.md) — credit notes
  and re-billing.
- [Billing a month in Belgium](../facturation.md)
