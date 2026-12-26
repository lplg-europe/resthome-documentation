---
modules: [l10n_health_be_therlink]
sectors: [mr, gp]
---

# Therapeutic link

:::{rh-description}
Register, check and revoke at the eHealth platform the therapeutic link between a caregiver and a patient or resident.
:::

:::{rh-faq}
What is a therapeutic link?
: It tells the eHealth platform that a caregiver treats a patient, so that the health hubs open the patient's data to them.

Who can register a therapeutic link?
: The link is registered with the certificate of a doctor, a nurse, a dentist, a midwife or a pharmacist.
:::

A **therapeutic link** tells the eHealth platform that a caregiver treats a
patient: the health hubs then open the patient's data to that caregiver.
WideCare registers the link, checks it and revokes it.

## Before you start

- The patient or resident has a **NISS**.
- A practitioner certificate: your own, or else the one chosen in the eHealth settings.
- The menu **eHealth → Therapeutic links → Therapeutic links** shows to the eHealth practitioners and managers.

## Register a link

1. On the record of the patient or resident, click the **TherLink** smart button and create a link.
2. Choose the **Link Type**: **GP consultation** is proposed; others include **Consultation**, **Specialist consultation**, **Nurse referral** and **Pharmacy delivery**.
3. Give the **Proof Type** of the patient's presence: **eID card read**, **ISI+ card read**, or an encoded eID (home visit, no card, technical problem), with the **eID card number** or the **ISI+ card number**.
4. Give an end date only if the link has to stop. Left empty, eHealth applies the usual duration of the type.
5. Click **Register at eHealth** and confirm.

## Check and revoke

**Check at eHealth** asks whether the platform knows the link. On an active link, **Revoke** ends it; no proof is needed.

The link shows as **Draft**, **Active**, **Revoked**, **Not found at eHealth** or **Error**, with the message of the platform in case of an error.

## Going further

- [eHealth consent](consentement.md)
- [Chapter IV agreements](chapitre-iv.md)
- [Electronic prescriptions (Recip-e)](recip-e.md)
