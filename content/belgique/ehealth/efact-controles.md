---
modules: [l10n_health_be_efact, l10n_health_be_perdiem_ehealth]
sectors: [mr, csj]
---

# eFact checks

:::{rh-description}
What WideCare checks in an eFact batch before it leaves for the mutuality, why each problem would be rejected, what to do, and how to hold back the services that block the envoi.
:::

:::{rh-faq}
Why is the Send button of my eFact batch hidden?
: The batch is not **Ready** yet, is already in the send queue, or its insurability coverage is not **OK**. A blocking check does not hide the button: the send is refused and names the problem. Open **Checks**, fix each problem, or click **Hold back what blocks the envoi** to send the rest.

Does a warning stop the send?
: No. Only a **Blocking** check stops it, and a **Blocking in production** check in production. A warning deserves a look.
:::

Before a batch leaves, WideCare inspects it against everything it can verify
without asking the insurer: the **Checks** button of a batch in Draft or Ready
is green (**Checks OK**), amber (**Warnings**) when only warnings remain, or red with the number of problems found. This page
lists those problems. The whole month, from the period to the responses, is in
[Electronic invoicing (eFact)](efact.md).

## What the checks look for

| Problem | Why the insurer would reject it | What to do |
|---|---|---|
| **A check could not run** | WideCare could not verify this point: nothing says the file would pass. | Report the error shown under **Detail** to your support. The envoi stays blocked until the check runs again. |
| **Period ≠ billed days** | The billed period spans more days than it bills (reject **302240**). | Regenerate the **billing period**, not the batch — the allowance is then split around the absence. |
| **Forfait past intervention end** | The line bills beyond the death or departure date. | Regenerate the period, or issue a credit note. |
| **Future-dated billing** | The last billed day has not elapsed (reject **300610 / 500610**). | Transmit once the month is over (M+1). |
| **Union code instead of a member fund** | Billed under a federation code; the insurer wants the member fund. | Re-run the MDA, or assign a member fund to the resident. |
| **Insurability not confirmed** | No usable MDA covering the billed period. | Click **Re-run MDA** on the batch. |
| **Not insured per MDA** | The insurer answered *"not insured"* for the period. | Use **Put non-insured on the waiting list** (see below). |
| **CT1/CT2 would be sent empty** | The titularity codes resolve to zeros (reject **202703**). | Re-run the MDA for the billed period, then regenerate the message. |
| **Insurability comes from a STUB run** | A simulated MDA **fabricates** the titularity codes. | Run a real MDA, then regenerate the message. |
| **Insurability from the test environment** | The MDA was obtained in acceptance; test answers carry fictitious data. | Re-run the MDA in production, then regenerate the message. |
| **Insurability answer is N days old for a period still running** *(warning)* | Billing ahead: the titularity may have changed since. | Re-run the MDA before sending. |
| **Latest MDA failed — insurability is stale** *(warning)* | What is displayed is left over from an older successful run. | Settle the cause with the insurer, then re-run the MDA. |
| **Resident resolves to another federation** | The resident's mutuality belongs to another union than the batch's. | Check the resident's mutuality and re-run a real MDA for the billed period, then regenerate the message. |
| **No CM contact point (PUC) for this resident** | CM routes its invoices through two contact points (134 FR, 120 NL); the resident's is not set. | Set **CM Contact Point (PUC)** on the resident, or the establishment default on its region profile. |
| **Same service billed N times** | The same service appears twice for the same resident and days. | Regenerate the batch; delete any duplicate added by hand. |
| **Corrective invoice with nothing to reference** | A credit line must name the invoice and envoi it corrects; nothing is found. | Regenerate the batch. A real correction is raised from the envoi that carried the original invoice. |
| **Supplements without a forfait — not billed** *(warning)* | ET50 supplements cannot leave without the resident's forfait: they are left out of the file. | Bill the resident's forfait for the period (check their mutuality and stay), then regenerate the message. |
| **No OA agreement in force for the billed period** *(warning)* | The insurer has agreed to nothing for the period: the usual cause of a **300448** reject. | Get the agreement decision recorded, or hold the service back. Billing anyway is legitimate when the agreement is still in flight. |
| **Billed category differs from the OA agreement** | The agreement in force grants another Katz category than the one billed. | Regenerate the eFact: it re-bills at the agreed category. File a category change only if your category is the right one. |
| **Billed window starts before the declared admission** | Days are claimed before the admission date declared to the insurer. | Check the stay: its start date may be wrong, or the month should not be billed. Then regenerate the eFact. |
| **First day not reimbursed at this admission time** *(warning)* | The admission is after noon on the first billed day (reject **300553**). | Check the admission time on the stay. If it is right, bill from the next day. |
| **Last day not reimbursed at this departure time** *(warning)* | The departure is before 14:00 on the last billed day (reject **300653**). With no departure time recorded, 12:00 is sent. | Record the real departure time on the stay. If it is before 14:00, the last billed day is the day before. |
| **Admission date unknown to the mutual insurer** *(warning)* | The admission date declared matches none that the OA accepted (reject **200520**). | Correct the admission date of the stay, or send the admission request for that date. |
| **Sector not licensed for this INAMI number** | The service's sector (MR, MRS…) is billed under an approval that does not license it. | Record the sector on the approval whose INAMI number licenses it (tab **Sectors**), then regenerate the eFact. |
| **Billed window contradicts a recorded absence** | The line claims days the recorded absences exclude (rejects **300545 / 302240**). | Regenerate the **billing period**: the allowance is then split around the absence. On a resend, correct the rejected line. If the absence itself is wrong, fix it first. |
| **Service not linked to a stay** *(warning)* / **No forfait code for this category in its sector** | Without a stay, or for a category its sector does not bill, the envoi would use another sector's pseudo-code. | Link the service to the resident's stay; for the category, check the evaluation and agreement, then regenerate. |
| **Credit note and re-invoice split across envois** / **Re-invoice without its credit note** | The two halves of a correction must travel together. | Release both halves for the same month, or take this one out until its partner is ready. For a re-invoice whose credit note is gone, remove the line, then raise the credit note again from the envoi being corrected. |
| **Credit notes left out of this envoi** *(information)* | Some credit lines are not in the envoi; sending them would reject the whole file. | Nothing, unless the reason given is wrong. |
| **Services excluded from eFact** *(information)* | Services taken out on purpose that will not be claimed again. | Nothing, unless one was excluded by mistake. |
| **Reintroduction of unresolved rejects** | The batch claims again services whose reject cause is not marked as settled. | Fix the cause, then tick **Reject cause resolved** on the batch. |
| **Residents not in this envoi** *(warning)* | Residents of the period are held by another envoi, for instance a rejected one that was waived. | Open that envoi and click **Release the services**. |
| **Care forfait and incontinence rebate are split** *(warning)* | The two must travel together (rejects **300458 / 300459**). | Put the missing half back in the envoi, or take this one out. |
| **Service without its own pseudo-code** | The service has no billing code of its own to declare. | Set the billing code of the service, then regenerate the message. |

The wording above is the check's **Problem**; its **What to do** column on
screen gives the exact action for your case. When the record to correct is
known, the tool icon at the end of the line opens it.

## When the MDA coverage blocks

Each batch carries an **MDA Coverage** badge — **OK**, **Partial (not
insured)**, **Missing** or **Pending** — with a count of the residents that can
actually be sent (*"5/7 sendable"*). The same indicator appears in the period's
eHealth tab.

The **Send** button stays hidden until coverage is **OK**. When part of the
batch blocks the envoi, you do not have to choose between delaying everyone
and sending a file the insurer will turn back:

- **Hold back what blocks the envoi** — the main button as soon as a service
  blocks. It moves every service the insurer would reject (MDA answered *"not
  insured"*, or OA agreement still awaited) to the waiting list, each with the
  reason that will release it. The rest of the envoi can then be sent.
- **Put non-insured on the waiting list** — the narrower gesture: only the
  services the MDA answered *"not insured"* for.
- **Re-run MDA** (eHealth managers) — asks the insurers again for the residents
  that need it. The requests are queued and sent one at a time: a banner
  **Insurability refresh in progress** counts the residents still queued. Click
  **Refresh** to update it, then regenerate the message once the queue is
  empty.

![Draft eFact batch blocked by a not-insured resident, with the Hold back what blocks the envoi and Put non-insured on the waiting list buttons](../../assets/screenshots/efact/efact-retenir-bloquant.webp)

The held services leave with a later envoi, with their own dates, once the
insurer has answered — see [Services on hold (eFact waiting list)](efact-attente.md).

:::{admonition} Batches held before the waiting list
:class: note

A batch held as a whole (state shown by the **Held batch** banner) dates from
before the waiting list. **Release Held** puts it back into circulation once
coverage is **OK**; the lines of a resident whose fund changed are rerouted to
the batch of the right insurer. New generations no longer create held batches.
:::


## Going further

- [Electronic invoicing (eFact)](efact.md)
- [Services on hold (eFact waiting list)](efact-attente.md)
- [eFact rejections](efact-rejets.md)
