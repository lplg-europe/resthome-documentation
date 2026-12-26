---
modules: [l10n_health_be_recipe]
sectors: [mr, gp]
---

# Electronic prescriptions (Recip-e)

:::{rh-description}
Prescribe electronically on Recip-e from WideCare, from a treatment or from the patient or resident record, follow the prescription and revoke it.
:::

:::{rh-faq}
Who can prescribe on Recip-e?
: Doctors, dentists and midwives, with their own eHealth certificate.

What does the pharmacy need?
: The prescription number, the RID: the pharmacy scans it from the patient's eID or from the printed proof.

Can one prescription carry several medicines?
: No. Recip-e takes one medicine per prescription.
:::

**Recip-e** is the national service for electronic prescriptions. A doctor, a
dentist or a midwife files the prescription there from WideCare; the pharmacy
reads it by its number, the **RID**.

## Before you start

- Your own eHealth certificate is on your user: **Add My Certificate (.p12)** in **My Preferences**.
- The patient or resident has a **NISS**.

## Prescribe from a treatment

- On a treatment that is active, or still waiting to be accepted by the nurse, click **Prescribe on Recip-e**.
- When you add a treatment, **Add and Prescribe on Recip-e** does both at once.
- In the list of treatments, select the medicines of one person, then choose **Prescribe on Recip-e** in the actions of the list.

WideCare prepares one prescription per medicine and period, with its posology; the start date is never in the past. You can also open **eHealth → Recip-e → Electronic prescriptions**, or the **Recip-e** button on the record of the patient or resident, and create a prescription there.

## Check and send

1. Check the **Prescription Type**: **P0 — not reimbursed** is proposed. Choose **P1 — reimbursed**, or **P2 — reimbursed, Chapter IV**, when the medicine is reimbursed.
2. Check the medicine and its posology. An **Expiration Date** left empty means three months.
3. Click **Send to Recip-e** and confirm. The prescription is filed under your name and receives its **RID**.

## Follow and revoke

**Refresh status** asks Recip-e where the prescription stands: **Sent**, **Delivered** or **Revoked**. To withdraw it from every pharmacy, fill in the **Revoke Reason**, click **Revoke** and confirm. A prescription in **Error** was not filed: read the message, correct and send it again.

## Going further

- [Treatments](../../medicaments/traitements.md)
- [Chapter IV agreements](chapitre-iv.md)
- [Therapeutic link](lien-therapeutique.md)
