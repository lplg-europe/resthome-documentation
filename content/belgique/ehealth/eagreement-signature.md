---
modules: [l10n_health_be_perdiem_ehealth, l10n_health_be_eagreement_light, resthome_mr_ehealth, l10n_health_be, healthcare_base]
sectors: [mr, csj]
---

# Responsible practitioner and annex signatures

:::{rh-description}
Sign eAgreement Annexes 10 and 11 in WideCare for a nursing home (MR/MRS): responsible practitioner, NIHII resolution and paperless, rule-compliant signing.
:::

:::{rh-faq}
Who is the responsible practitioner on an eAgreement request?
: It is the clinician who carried out the Katz assessment (the assessor), not the person who sends the request — a medical secretary can perfectly well submit it. WideCare records their personal NIHII on the request. If they have no NIHII, the request borrows the identity of the head nurse, then of the coordinating physician configured in the eHealth settings.

Where do I enter a caregiver's NIHII and signature?
: On their employee record (Employees app, Nursing Home tab). The NIHII, role and **Personal signature** live on the employee — not on a user account — so that caregivers who sign occasionally do not consume a user license.

How do I sign an Annexe 10 or 11 without printing or scanning?
: Upload a **Personal signature** on the employee record (or save it from the Katz signing window), then, on the eAgreement request in Draft, click Sign Annexe 10 (or Sign Annexe 11). WideCare places your signature on the PDF and marks it signed. If no image is configured, the old print / sign / scan route remains possible.

Is the Annexe 7 signed?
: No. On an admission or readmission request, **Generate prefilled Annexe 7** fills it in with the resident, health insurer and stay data, and it is sent as is, without a signature: it has no signing button and no **Annex signed** switch.

Who is allowed to sign an Annexe 10 (signature rules)?
: By default, a physician OR a nurse. A physician's signature becomes mandatory for a Katz category D (or Cd) and for a quick revision (a new assessment less than 6 months after the previous one). The Annexe 11 is signed by the institution's manager, with no medical rule.

Can I sign on behalf of a colleague?
: No. The signer is always the logged-in user: everyone signs with their own personal signature, since the signer's name and role appear on a legal annex. The actual author remains tracked in the log.

What happens for a foreign physician without a Belgian NIHII?
: Tick "Foreign physician (no Belgian NIHII)" on their employee record (visible only for a physician). WideCare then uses the generic number provided by the eHealth specification for foreign practitioners, accepted by the insurance bodies.
:::

An [eAgreement](eagreement.md) request must designate a **responsible
practitioner** and carry a **signature** on its annexes. This page explains the
two mechanisms WideCare puts in place:

- **Who is identified** as the responsible practitioner on the electronic request
  — and how their **NIHII** number is determined automatically;
- **How to sign** **Annexes 10 and 11** directly in the application, from a
  stored **signature image**, instead of printing, signing and scanning. The
  **Annexe 7** is sent without a signature.

The signing buttons appear on the **eAgreement request** (reachable from the
resident record or the billing period). Identities are configured on the
**employee record** and in the **eHealth settings**.

:::{admonition} Two identities not to confuse
:class: note

- **The responsible practitioner**: the **electronic** identity recorded in the
  request sent to the health insurer — the clinician who carried out the **Katz**
  assessment. WideCare **resolves it automatically** (see below).
- **The signer**: the person whose **signature image** is placed on the annex
  **PDF**. It is always **you** (the logged-in user).

In most cases these two roles coincide, but they are distinct: a secretary can
send a request whose responsible practitioner is the nurse who scored the Katz.
:::

## The responsible practitioner

The responsible practitioner is the **clinician who carried out the
[Katz](../katz.md) assessment** — the assessor — **not** the person who
sends the request. WideCare determines their **NIHII** by walking down a fallback
chain, so that a consistent identity is always transmitted to the health insurer.

| Order | WideCare uses… | When |
|---|---|---|
| 1 | **The Katz assessor**, if they have a personal NIHII | Normal case |
| 2 | The configured **Head Nurse** (their NIHII) | The assessor (nurse, care assistant) has no NIHII |
| 3 | The configured **Coordinating Physician** (their NIHII) | Neither the assessor nor the head nurse has a NIHII |
| 4 | The **Generic nurse NIHII** of the federated entity | Last resort, no NIHII available |

:::{admonition} Katz category D: a physician is mandatory
:class: warning

For a Katz **category D** (or **Cd**), the specification requires a **physician**
as the responsible practitioner. WideCare then uses the assessor if they are a
physician (with a NIHII), otherwise the configured **coordinating physician**. If
no physician is available, sending is **blocked** with an explicit message:
configure a coordinating physician in the eHealth settings.

A request of category **D** can also be **sent** only by a user whose **eHealth
Role** is physician: WideCare refuses the send to anyone else.
:::

:::{admonition} The generic number is a last resort
:class: info

If no one in the chain has a usable NIHII, WideCare falls back on the **Generic
nurse NIHII** of the federated entity: the number it gives a nurse without
their own. This is a safety net: for a correct identity, enter the caregiver's
personal NIHII, or at least a fallback head nurse and coordinating physician.
:::

## Where identities are stored (employee record)

A caregiver's **NIHII**, **role** and **Personal signature** live on their
**employee record**, not on a user account. This way, a caregiver who signs an Annexe 10 from
time to time **does not consume a user license**: they only need to exist as an
employee.

**Employees app → employee record → Nursing Home tab.**

| Field | What it is for |
|---|---|
| **INAMI Number** (NIHII/INAMI number) | The caregiver's personal NIHII, used as the responsible practitioner on the eAgreement request. 11 digits. |
| **Role** | The job (nurse, head nurse, care assistant, physician…). It determines the eHealth role. |
| **eHealth Role** | Derived automatically from the care role: *nurse* (nurse / head nurse / care assistant) or *physician* (physician). Read-only. |
| **Foreign physician (no Belgian NIHII)** | Tick this for a cross-border physician without a Belgian NIHII. Visible only for a physician. |
| **Personal signature** | The signature scan (PNG/JPG, transparent background preferred), used wherever this person signs: the Katz scale (Annexe 10) and the eAgreement annexes. Shown for a nurse or a physician. |

:::{admonition} A clean signature image
:class: tip

No scan at hand? Draw the signature once in the Katz signing window and tick
**Save as my signature**: it is stored as your **Personal signature**, and
**Use my saved signature** reuses it the next time.

Prefer a **PNG image with a transparent background**, cropped to the strokes.
WideCare places it in the annex's "Signature" box while **preserving its
proportions** — a well-cropped image gives a clean result.
:::

## Configuring the fallback identities

**Settings → eHealth → eAgreement Light.** These settings provide the fallback
NIHII when the Katz assessor does not have their own.

| Setting | What it is for |
|---|---|
| **Head Nurse** | Their NIHII identifies the responsible practitioner when the assessor (nurse, care assistant) has no personal NIHII. |
| **Coordinating Physician** | Fallback when no nurse NIHII is available, and **mandatory** for a Katz category D. |

The last resort, the **Generic nurse NIHII**, is not in these settings: it
belongs to the federated entity of the approval (**eHealth → Configuration →
General → Federated entities**). Wallonia comes with one. In Brussels there is
none: a practitioner with a NIHII is needed. See also [eHealth and eFact
settings](../reglages-ehealth.md).

:::{admonition} The Katz category is for declaring, not for setting the amount
:class: note

The **dependency fee** is the **same amount** for all Katz categories (AViQ
rates); the category serves to **declare the resident's profile** to the health
insurer. A **D** category does, however, require a **physician** as the
responsible practitioner — hence the importance of the fallback coordinating
physician.
:::

## The foreign physician

A **cross-border** physician who does **not** have a Belgian NIHII cannot provide
a personal number. On their employee record (*physician* role), tick **Foreign
physician (no Belgian NIHII)**. WideCare then records on the request the **generic
number provided by the eHealth specification** for foreign practitioners, which
the insurance bodies accept. You have no number to enter yourself.

## Signing an annex in the application

Rather than **printing, signing by hand and then scanning**, WideCare places your
**Personal signature** on the annex PDF and saves it — a route compliant with the
**applicable signature rules**. The annexes concerned:

- **Annexe 10** — the Katz scale (care agreement);
- **Annexe 11** — the end-of-stay notification;
- **Annexe 14** — in a day care centre, the admission form, signed with
  **Sign Annexe 14**: see [The day care agreement](../centre-de-jour/accord.md).

The **Annexe 7** (admission, readmission) is not signed:
**Generate prefilled Annexe 7** fills it in and it is sent as is.

![An end of stay in Draft: the Sign Annexe 11 button, the three statuses, the reason of the end, and the annexe already filled in](../../assets/screenshots/ehealth/annexe11-a-signer.webp)

The path, on a request in **Draft**:

1. **Generate the annex** if not already done (Annexe 10 is produced from the
   Katz; Annexe 11 from the request, with **Generate prefilled Annexe 11**).
2. Click **Sign Annexe 10** (or **Sign Annexe 11**). These buttons appear only
   in Draft, when the annex exists and is **not yet signed**.
3. In the window that opens, check the **Signer** (always you), their
   **role**, the **signature date** and the signature **preview**.
4. Click **Sign & replace PDF**. WideCare regenerates a clean PDF, places the
   signature on it and ticks the annex as **signed** (a green ✓ "Signed" appears
   next to the annex).

:::{admonition} Sending without signing: possible, but on your responsibility
:class: warning

WideCare does **not block** the send when an annex is unsigned — it asks you to
confirm. The purple button shows what is left to do (for instance
**Sign Annexe 10** or **Sign Annexe 11**), and the grey **Send Request** button
displays *"This request is not ready: an annex is missing or unsigned, or the
MDA does not cover the period. The purple button shows what is left to do. Send
it anyway?"*. Cancel to sign first, or confirm to send
with an unsigned annex. Confirming does not lift the other two causes: a
**missing** annex, or an insurability that does not cover the period, still
refuses the send.

If you confirm, the request leaves with an **unsigned annex** and WideCare records
a warning in the request's thread: *"Sent with an UNSIGNED annex"*. Since the
insurer decides **from that PDF**, an unsigned annex exposes you to a refusal —
you would then have to sign and resend the **whole** request.

Re-signing is safe: WideCare starts from a blank PDF each time, without stacking
signatures.
:::

:::{admonition} Replacing a PDF clears its signature
:class: note

Regenerating an annex, or uploading a new PDF over an existing one, resets the
annex to **not signed** — even if the document you upload already carries a
handwritten signature. Tick **Annex signed** again (Annexe 11), or sign again
with **Sign Annexe 10** or **Sign Annexe 11**, otherwise the next send will ask
for confirmation again.
:::

:::{admonition} Katz already signed during the assessment
:class: note

If the Katz assessment was **signed in the app** at scoring time, the Annexe 10
PDF already carries the signature: WideCare marks it **signed automatically** and
the step above is not needed.
:::

### Who can sign (signature rules)

| Situation | Allowed signer |
|---|---|
| Annexe 10 — standard case | **Physician OR nurse** |
| Annexe 10 — Katz **category D / Cd** | **Physician mandatory** (no nurse fallback) |
| Annexe 10 — **quick revision** (new Katz less than 6 months after the previous one) | **Physician mandatory** |
| Annexe 11 (end of stay) | **Institution manager** — no medical rule |
| Annexe 7 (admission, readmission) | Not signed: sent as generated |

If the rule requires a physician and the signer is not one, the signature is
refused with a message that quotes the applicable rule.

:::{admonition} Readmission after a long absence
:class: info

A **readmission** after more than 30 days of absence may require a **new Katz
assessment**, but it does **not** require a physician: the Annexe 10 can be signed
by a **physician OR a nurse**.
:::

### Everyone signs with their own signature

For safety, you can only sign **with your own** personal signature: the signer
is always the logged-in user, whose name and role appear on a legal annex
transmitted to the health insurer. Nobody can sign **on behalf of another**
clinician, whatever their rights. The **actual author** of the action remains
recorded in the audit log.

### If no signature is configured

If the signer has **no Personal signature** on their employee record, the window
warns you and the **Sign & replace PDF** button is not offered. Three options:

- **drop your signature** (PNG or JPG, transparent background preferred) into
  the preview of the window: it is saved on your profile and you can sign right
  away;
- **upload a Personal signature** on the employee record, then start again;
- **keep the manual route**: print the annex, have it signed, scan the signed
  document and re-upload it on the request (for the Annexe 11, tick **Annex
  signed**).

If your user is not linked to an employee record, no signature can be stored:
ask an HR manager to create your employee record, or keep the manual route.

## Key points to remember

- The **responsible practitioner** is the **Katz assessor**, not the sender;
  WideCare resolves their **NIHII** in a cascade: assessor → head nurse →
  coordinating physician → generic number.
- A Katz **category D** requires a **physician**; configure a fallback
  **coordinating physician** in the eHealth settings.
- The **NIHII**, **role** and **Personal signature** live on the **employee record**
  (*Nursing Home* tab) — no user license needed for caregivers who sign
  occasionally.
- **Sign Annexe 10 / 11** places your personal signature on the PDF: no more
  printing / signing / scanning. The **Annexe 7** is sent unsigned. An unsigned
  Annexe 10 or 11 can still be sent, after a confirmation, but exposes you to a
  refusal.
- **Signature rules**: physician OR nurse by default; **physician mandatory** in
  category D or a quick revision (< 6 months).
- You sign **only with your own** signature: nobody signs on behalf of a
  colleague.

## Further reading

- [Agreements (eAgreement)](eagreement.md)
- [Refused agreement (eAgreement) — causes and solutions](eagreement-refus.md)
- [The dependency scale (Katz)](../katz.md)
- [eHealth and eFact settings](../reglages-ehealth.md)
- [eHealth overview](index.md)
