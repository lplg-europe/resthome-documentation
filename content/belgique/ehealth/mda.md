---
modules: [l10n_health_be_mda, l10n_health_be_perdiem_ehealth, resthome_geriatric_mda]
sectors: [mr, csj]
---

# Resident insurability (MDA)

:::{rh-description}
Check a nursing home resident's insurability via MDA (MyCareNet) in WideCare — health insurance fund, BIM status, individual or batch check.
:::

:::{rh-faq}
How do I check a resident's insurability (MDA)?
: From the resident's record, click **Verify Insurability**; from a billing period, **Check MDA**. WideCare queries MyCareNet/WalCareNet and confirms coverage, as an individual check (immediate) or as a batch for a whole period.

What does WideCare update after a successful MDA?
: The actual health insurance fund (insurer), the BIM status, the membership number, and the date of death if the insurer reports it. Date of birth and sex are overwritten with the insurer's values — a birth date that disagrees with the NISS gets the eFact rejected — and each change is listed in the resident's thread.

Why can't I edit a resident's date of birth any more?
: Once an MDA reply exists, the fields it owns (name, date of birth, sex, insurer) are locked so a manual edit cannot contradict the insurer. A manager can lift the lock record by record with "Allow manual identity edit", but the next MDA refresh will overwrite the manual value.

What should I do if a resident isn't insured?
: Don't bill them under third-party payer (tiers payant) for the period, or the invoice will be rejected. Clarify the situation with the resident or their health insurance fund, and bill the amount to the resident in the meantime.
:::

Before billing, you must make sure the resident's **insurability is in order** and
know their exact **health insurance fund**. The **MDA** queries **MyCareNet /
WalCareNet** for you and retrieves up-to-date information for a given
**period**. It's the essential prerequisite before sending
[eFact](efact.md).

Menu: **eHealth → Insurability → MDA Requests** (and **MDA Batches**).

![MDA requests list: one row per request with the resident, the current and responding health insurance funds, the period and the status](../../assets/screenshots/ehealth/20-mda-liste.webp)

## What the MDA retrieves

- **Insured or not** for the period.
- The **health insurance fund (OA)** that actually responded — compared with the
  one on the profile (a **change** of health insurance fund is detected and flagged).
- The **BIM status** (increased reimbursement).

![MDA request for a beneficiary with BIM status: the BIM confirmed box is ticked and the CT1/CT2 codes are those of increased reimbursement](../../assets/screenshots/ehealth/25-mda-bim.webp)
- The **coverage periods** (start/end dates; several sub-periods if the insurance
  changed during the interval).
- The **membership number** with the health insurance fund.
- Where applicable: **third-party payer (tiers payant)**, **date of death** reported
  by the OA, and depending on the request, the **reference pharmacy**, the **DMG**,
  the **palliative status**, or a **hospitalization**.

When the mutuality reports a **palliative status**, WideCare ticks **Palliative
Care** in the resident's **Wishes** tab, with its start date, and notes it once
in the resident's thread. It only ever ticks: a status no longer reported does
not untick it, and a date typed by the team is kept. A simulated (stub) answer is
ignored.

:::{admonition} The "not in order" case
:class: warning

If the beneficiary codes come back as zero (insured but unpaid contributions /
a problematic file), WideCare shows an **alert**: the resident is affiliated but
**not in order**. Clarify this with them or their health insurance fund before
billing the OA.
:::

## Prerequisites

:::{admonition} To check
:class: warning

- The resident has a valid **NISS** — or, failing that, their **Insurance Member
  Code** (membership number with the health insurance fund).
- The facility's **INAMI number** is configured.
- The **eHealth certificate** is active.

The **profile's health insurance fund** isn't blocking (the actual OA is
identified by the response), but filling it in helps spot changes.
:::

WideCare also applies automatic period rules: the end must be after the start, at
most **5 years** of history, and a standard MDA doesn't go beyond the current month.

## Individual check

**Verify Insurability** is shown to the head nurse, the administrative staff
and the management.

1. On the resident's record, click **Verify Insurability** (shown once the
   NISS or the **Insurance Member Code** is filled in). The check runs at
   once, for the current month, insurability only: there is nothing to fill in.
2. Review the summary and the insurability periods; **View MDA request** opens
   the full request.
3. To ask for more (hospitalisation, pharmacy, DMG, palliative status) or
   another period, click **New check**: the full **Check Insurability** window
   opens for the same resident; choose and click **Check**. An **MDA request**
   created in **eHealth → Insurability → MDA Requests** is sent with
   **Send (Sync)**.

![Resident record with the Verify Insurability button and the insurability banner](../../assets/screenshots/efact/mda-verifier-assurabilite.webp)

![Check Insurability window with the insurer's answer, View MDA request and New check](../../assets/screenshots/efact/mda-reponse-resume.webp)

![Full Check Insurability window opened by New check: identification, period mode, data to request from the OA and Check](../../assets/screenshots/efact/mda-fenetre-verifier.webp)


![Completed MDA request, Insurability tab: three coverage periods with their CT1/CT2 codes and the health insurance fund code](../../assets/screenshots/ehealth/21-mda-reponse.webp)

:::{admonition} Without the NISS
:class: tip

A health insurance fund sometimes gives only the membership number — test
beneficiaries, for instance. Enter it in **Insurance Member Code** and click
**Verify Insurability**: when no fund is chosen on the record, WideCare asks the
national unions one after the other. The NISS the fund answers with is written on
the record — unless another record already carries it, in which case the thread
says so and nothing is written.


![Health Insurance group of a resident without NISS, with the Insurance Member Code filled in and no fund chosen](../../assets/screenshots/efact/mda-code-affilie.webp)

:::

:::{admonition} One MDA per resident and per period
:class: note

Running a check again for the same resident and the same period **reuses** the
existing request — no duplicate.
:::

### Hospitalisation reported by the fund

In the **Check Insurability** window, tick **Hospitalisation** among the data to
request. When the fund reports a hospital stay, **Create billing absence** opens a
new hospitalisation absence for the resident, pre-filled with the admission date
and the hospital, so the allowance is not billed over the hospitalised days.

## Batch check (recommended at the start of the month)

For a whole period, run the **batch** check: select the residents (you can
**paste a column** of names/NISS), the period, and send the whole batch at once.

From the list of residents, select them and choose **Create MDA Requests** in the
**Actions** menu.

When the selected residents belong to different approvals, WideCare makes one
batch per approval.

- **Immediate send (Sync)**: for small volumes.
- **Grouped send (Async)**: for **large monthly batches** — the request goes out,
  and the response is retrieved a bit later with **Check responses** (requires at
  least 2 residents).
- **Create Drafts**: prepares the requests without sending them.

The batch shows **counters**: Insured, Not insured, Errors, Pending, and
"Deaths detected". From the admission list, the same batch checks the **waiting
list**: see [Admitting a resident in Belgium](../admission.md).

![MDA batch with its counters — Insured, Not insured, Errors, Pending — and the list of residents in the batch](../../assets/screenshots/ehealth/22-mda-lot.webp)

:::{admonition} The right habit
:class: tip

Run a batch MDA **at the start of the month**: the generation of the period
loads its results (**Load MDA Success**). Then, on the generated period,
**Check MDA** covers the residents still without a request — always before
**Generate eFact**. You avoid later eFact rejections caused by a wrong health
insurance fund or a loss of insurability.
:::

## Statuses

| Status | Meaning |
|---|---|
| **Draft** | Not yet sent |
| **Sent** | Transmitted (immediate send) |
| **Posted (Async)** / **Awaiting Response** | Transmitted in a grouped send, response awaited |
| **Success** | Response received, resident insured |
| **Not Insured** | Response OK, but resident not covered |
| **No Facet (closed-out)** | The platform closed the request without any answer from a mutuality (retry) |
| **Error** | The mutuality or the platform returned an error |

![MDA request whose response reports a beneficiary who is not insured for the period](../../assets/screenshots/ehealth/24-mda-non-assure.webp)

## Buttons

| Button | Effect |
|---|---|
| **Send (Sync)** | Immediate send, response right away |
| **Check Response** | Retrieves the response of a grouped send |
| **Retry** | Resets to draft and resends |
| **Contact OA** | In the thread's toolbar: opens a pre-filled e-mail to the mutuality that responded |
| **Contact CIN** | In the thread's toolbar: opens an e-mail to the inter-mutualist for a request the platform left without answer |

On a batch, the same actions exist in grouped form: **Send Sync**, **Send
Async**, **Check Responses**, **Retry Errors** and **Retry No-Facet**. In the
acceptance environment only, an eHealth manager also has **Drain queue**, which
clears a backlog of orphan responses that slows every check.

:::{admonition} A sending without a certain answer is never resent on its own
:class: note

If the answer to a sending is lost (time-out, interruption), WideCare does not
resend it automatically: it lists it under **eHealth → Configuration → Monitoring → Sends to
check**, where you say whether MyCareNet received it — see [eHealth](index.md).
:::

## What WideCare updates automatically

After a successful response, the resident record is **corrected automatically**:

- **Health insurance fund (OA)**: if the OA that responds differs from the profile,
  the profile is updated (and the OA created if it was missing).
- **BIM status** and **membership number**.
- **Date of birth** and **sex**: the insurer's values **win**, even when the record
  already holds something else (see below).
- **Date of death** if the OA reports it → alert on the record.

### On identity, the insurer wins

Date of birth and sex are **overwritten**, not merely filled in when empty. This is
deliberate: a birth date that disagrees with the NISS gets the **eFact rejected**,
and a typo entered at admission would otherwise survive every check — the operator
believing the MDA had validated the file. The insurer applies the same rule.

When an existing value changes, WideCare posts **MDA — identity corrected** in the
resident's thread, listing each change as ~~old~~ → **new**. Nothing moves silently.

:::{admonition} The date of death is the exception
:class: note

If the insurer reports a **date of death** that differs from the one on file,
WideCare **does not** overwrite it: it posts *"MDA — date of death differs"* and
leaves you to arbitrate. That date closes the stay and caps the allowance — too
consequential to change automatically.
:::

### Identity fields are locked after the first reply

Once a resident has an MDA reply, the fields the MDA owns — name, date of birth,
sex, health insurance fund — become **read-only** on the record. It prevents a
manual edit from silently contradicting what the insurer holds.

The lock is not absolute:

- **before** any MDA the fields are free — that is how you create a candidate;
- a **manager** can lift it record by record with **Allow manual identity edit**.

:::{admonition} Lifting the lock is temporary
:class: warning

Use **Allow manual identity edit** only when the insurer's reply is genuinely
wrong. The **next MDA refresh overwrites your correction** — settle the disagreement
with the insurer rather than maintaining the difference by hand.
:::

:::{admonition} Safeguard for special schemes
:class: warning

For residents under a **special scheme** (INIG, EEC, Fedasil, foreign, private…),
WideCare **does not overwrite** the profile's health insurance fund: a message
explains that the MDA response was ignored so as not to break a non-standard
coverage.
:::

## Loss then return of insurability

WideCare compares with the previous check, and shows the result in the **eHealth**
tab of the billing period, under **MDA overview**:

- **Insured → not insured**: WideCare posts a note on the billing period and
  lists the resident under **No longer insurable**. On the eFact batch, **Put
  non-insured on the waiting list** (or **Hold back what blocks the envoi**) moves
  their services to the eFact waiting list, with the reason **Awaiting
  insurability (MDA)**; the batch can then leave without them.
- **Not insured → insured**: the resident is listed under **Insurable again**.
  At the next **Generate eFact**, the services held for insurability are released
  and leave with the next sending to the health insurance fund, on their own
  dates. There is no separate action to run.

See [Services on hold (eFact waiting list)](efact-attente.md).

## Error handling

| Situation | What to do |
|---|---|
| **No Facet** (platform) | **Retry No-Facet**; if it persists, **Contact CIN** |
| **OA rejection** | **Contact OA** (reason shown) |
| **Technical error** | **Contact CIN** |
| **Resident with no health insurance fund** | Non-blocking: the actual OA comes from the response |
| **Pending (grouped)** | **Check responses** or wait |

## Learn more

- [MDA errors — causes and solutions](mda-erreurs.md)
- [Electronic billing (eFact)](efact.md)
- [Agreements (eAgreement)](eagreement.md)
- [Billing overview](../../facturation/index.md)
