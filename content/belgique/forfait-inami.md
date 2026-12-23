---
modules: [resthome_mr_billing, l10n_health_be_perdiem_billing, l10n_health_be_eagreement_light, l10n_health_be]
sectors: [mr]
---

# The INAMI dependency allowance

:::{rh-description}
The INAMI dependency allowance in nursing homes (MR/MRS): from the Katz assessment to the category, the amount billed to the insurer, and the OA agreement.
:::

:::{rh-faq}
What is the INAMI dependency allowance?
: It is the daily amount covered by the health insurance fund for a resident's dependency-related care. Under the AViQ rates, it is a single amount, the same for all Katz categories (including O), calculated on days of presence and billed to the insurer (OA) via eFact, not to the resident. The category is used to declare the correct profile and to obtain the health insurance fund's agreement.

Does the allowance amount depend on the Katz category?
: No. Under the AViQ rates, the dependency allowance is the same daily amount for all categories, including category O (independent). The category does not change the amount: it is used to declare the correct dependency profile to the health insurance fund and to obtain the agreement (eAgreement). The rate remains configurable per category in Configuration → Rates and Rules → INAMI Rates if a convention requires it.

How is the dependency allowance calculated?
: Allowance = the daily allowance rate (identical for all categories) × the number of billable days of presence over the INAMI intervention period. Absences reduce the days; on the day of departure and the day of return, the time decides whether the day counts (noon, or 14:00 for a return from a hospitalization). The applicable rate is the one in force on the billing date.

Why does the billed category sometimes differ from the clinical category?
: The health insurance fund reimburses the category it approved in the agreement (eAgreement), not necessarily your latest assessment. Until a change is accepted by the insurer (OA), WideCare keeps billing the previous category to avoid a rejection.

Who pays for the dependency allowance?
: The allowance is covered 100% by the health insurance fund (third-party payer, via eFact). Accommodation (the room) is a separate line, charged to the resident.

Is the allowance billed for a resident without a validated Katz?
: No. Without a validated Katz there is no category and no allowance; the period shows **No Katz** on the resident's row. Validate the Katz: the months still open update on their own when **Automatic billing refresh** is on.
:::

The **dependency allowance** is the **daily** amount covered by the health
insurance fund for a resident's **care**. It depends on their **degree of
dependency**, measured by the **[Katz assessment](katz.md)**, and it
is sent to the insurer (OA) via **[electronic billing (eFact)](ehealth/efact.md)**.

This page explains the full chain: **Katz assessment → category → billed amount**.

## From the Katz assessment to the category

The [Katz assessment](katz.md) rates the six daily activities (washing,
dressing, transferring, toileting, continence, eating) and the orientation in
time and space from **1** (independent) to **4** (fully dependent). From these ratings, WideCare
computes a **dependency category**, which is **declared to the health insurance
fund**:

| Category | Dependency | INAMI allowance | eFact pseudo-code MR | eFact pseudo-code MRS |
|---|---|---|---|---|
| **O** | Independent | Yes | 123015 | — |
| **A** | Mild | Yes | 123037 | — |
| **B** | Moderate | Yes | 123059 | 120016 |
| **C** | Severe | Yes | 123074 | 120038 |
| **Cd** | Severe, with disorientation / dementia | Yes | 123096 | 120053 |
| **D** | Dementia (specialist diagnosis) | Yes | 123457 | — |
| **Ccoma** | Comatose | Only with the **Cc accreditation** — see [Belgian settings](reglages.md) | — | — |

:::{admonition} Pseudo-code and INAMI nomenclature code
:class: note

eFact sends the allowance under its **pseudo-code**, shown in the **Pseudo-code
(Z4)** column of a resident's billing lines in the period. A short stay has its
own series. The
**INAMI Code** of a billing line (770501 for category O up to 770545 for Cd) is
the INAMI nomenclature number of the allowance (Annexe 12): it is not what eFact
sends.
:::

:::{admonition} The amount is the same for all categories
:class: important

Under the **AViQ** rates, the **amount** of the dependency allowance is
**identical for all Katz categories**, including **O**: a **single daily rate**,
indexed each year. The category therefore does
**not change the amount** — it is used to **declare the correct profile** to the
health insurance fund (the **OA agreement**) and for the **care standards**. The
rate remains **configurable per category** in *Configuration → Rates and Rules → INAMI Rates* if a
convention requires it.
:::

:::{admonition} No validated Katz, no allowance
:class: warning

A resident without a **validated** Katz assessment has **no category**: when
the period is generated, their accommodation is billed but **no allowance**,
their row shows **No Katz**, and the period's thread names them. Validate the
Katz assessment: the months still open update on their own when **Automatic
billing refresh** is on, and the allowance is billed with the right category.
For a month already invoiced or sent, click **Refresh** on the period.
:::

:::{admonition} Comatose patient
:class: info

The allowance for **comatose** patients is a special **federal** allowance: it
requires a specific **accreditation** of the facility. Without it, the
corresponding allowance line is not generated (accommodation is still billed).
:::

## How the amount is calculated

The allowance billed for a resident follows a simple rule:

> **Allowance = the daily allowance rate (the same for all categories) × the number of billable days of presence**

- The **days of presence** are counted over the **INAMI intervention period**
  (from admission to the end of intervention), **minus absences**. This period can
  be **shorter** than the accommodation (admission mid-month, departure, death, end
  of intervention before the room is vacated).
- An **absence** (hospitalization, holidays) **reduces** the number of days.
  On the day of departure and the day of return, the **time** (Brussels time)
  decides: leaving at **12:00** or later, or coming back before **12:00** —
  before **14:00** from a hospitalization — still counts as a present day; a
  hospitalization shorter than 24 hours that spans midnight counts as **one**
  day of absence (see [Billing a month in Belgium](facturation.md)).
- The **rate** applied is the one **in force on the date** of billing; it is
  indexed over time (see below).

:::{admonition} Allowance = health insurance fund · accommodation = resident
:class: tip

The **dependency allowance** is covered **100% by the health insurance fund**
(third-party payer, via eFact). **Accommodation** (the room) is a **separate
line**, charged to the **resident**. Both proceed in parallel over the same billing
period.
:::

## Clinical category and billed category

Two concepts coexist here, and it is important not to confuse them:

- The **clinical category** — your **latest validated Katz assessment**; it
  reflects the actual dependency and is used for care.
- The **billed category** — the one that appears on the invoice sent to the health
  insurance fund.

**They can differ.** The health insurance fund reimburses **the category it
approved** in the **[agreement (eAgreement)](ehealth/eagreement.md)**, not
necessarily your latest assessment. In practice:

- If an **OA agreement** is in force → we bill **the category of that agreement**.
- If a **category change** is requested but the agreement is **still pending** with
  the health insurance fund → WideCare **keeps the previous category** for billing.
- Otherwise → we bill the clinical category.

:::{admonition} Why this caution?
:class: warning

Billing a category that **diverges from the agreement** triggers a **rejection**
by the OA ("allowance incompatible with the agreement"). As long as the new
category is not **accepted by the health insurance fund**, WideCare therefore keeps
billing the old one. The clinically displayed category can thus be **higher** than
the billed one.
:::

## Worsening of dependency

If a resident's condition deteriorates, enter a **new Katz assessment** with an
**aggravation reason**. WideCare prepares the update of the care agreement
(**Annexe 10**), with the reason carried over automatically and the clinician's
**signature**. The **new category** only becomes **billed** once the **health
insurance fund's agreement is obtained** (see above).

## Configuring the allowance rates

The rates are configured in **Billing → Configuration → Rates and Rules → INAMI Rates**: one
**rate per Katz category**, with a **validity period**. WideCare applies the
rate in force on the billing date. For the **annual indexation**, click
**Generate a year** above the list: enter the amounts once and WideCare creates
the rates of every category for the year. **New** adds a single row. The same
screen also manages the **accommodation rate** (charged to the resident).

If an eFact is built for a year that has no rate yet, WideCare stops and offers
to open or create the rates of that year.

## Key points

- The **daily allowance** is the **same amount for all categories** (including
  **O**); the category is used to **declare the correct profile** to the health
  insurance fund (OA agreement).
- The billed allowance = **daily rate × days of presence** (INAMI intervention
  period, minus absences).
- We bill the **category agreed with the health insurance fund** (agreement), not
  necessarily the latest clinical assessment.
- **No validated Katz, no allowance**: validate it; the months still open
  update on their own when **Automatic billing refresh** is on.
- **Allowance = health insurance fund**, **accommodation = resident**, over the
  same period.

## Further reading

- [The Katz assessment](katz.md)
- [Electronic billing (eFact)](ehealth/efact.md) · [eFact rejections](ehealth/efact-rejets.md)
- [Agreements (eAgreement)](ehealth/eagreement.md)
- [Absences and hospitalizations](../facturation/absences.md)
- [Billing a month in Belgium](facturation.md)
- [FAQ](../faq.md) · [Glossary](../glossaire.md)
