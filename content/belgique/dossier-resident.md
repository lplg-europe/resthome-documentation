---
modules: [l10n_health_be, l10n_health_be_eid, resthome_mr_billing, l10n_health_be_perdiem_ehealth, resthome_mr_ehealth, l10n_health_be_mda, resthome_geriatric_be, resthome_geriatric_mda]
sectors: [mr, csj]
---

# The resident's file in Belgium

:::{rh-description}
What the Belgian pack adds to the resident's file in WideCare: the NISS and the eID reading, the mutualité (OA), the MR, MRS and short-stay sectors, the Katz category and the annexes at admission and transfer.
:::

:::{rh-faq}
Is the NISS mandatory to create a resident?
: No. You can create a resident without a NISS, but agreements (eAgreement) cannot be sent without it, so fill it in as soon as possible. An insurability check (MDA) can also be made with the mutuality membership number.

What is a BIS number?
: The number the Crossroads Bank issues to someone who is not in the National Register — a cross-border worker, a person under MediPrima. It has the NISS shape, with the birth month shifted by 20 or 40, and eHealth accepts it where a NISS is asked. WideCare recognises it and shows it in the NISS type field.

How do I fill in the identity from the eID card?
: With a card reader and the eID reader program on the workstation, click **Read eID Card** on the admission request or on the person's record in the **Contacts** app: WideCare fills in the identity and the NISS from the chip. See [Reading the eID card](lecture-eid.md).

What does WideCare do automatically when a stay starts?
: On top of the billing steps common to every country, it creates the admission eAgreement (Annexe 7) when the NISS is present.

Is a short stay (court séjour) a sector?
: No. It is a modality of an MR bed: tick Short stay on an MR stay, or choose CS at admission. WideCare refuses the short-stay flag on an MRS stay.

What happens if the resident has no validated Katz assessment?
: They have no Katz category: no INAMI allowance is billed for them, and the billing period shows **No Katz** on their row until a Katz is validated.
:::

In Belgium, the resident's file carries what the health insurers and eHealth
need: the **NISS**, the **mutualité**, the **sector** of the stay (MR, MRS) and
the **Katz category**. This page gathers what the Belgian pack adds to the
country-neutral record described in [Manage a resident](../residents/gerer-un-resident.md).

## The NISS

The **NISS** field holds the resident's national number: **11 digits** from the
National Register, in the format `YYMMDD-XXX-CC`. It is also a search key: you
can find a resident by typing their NISS.

- **National number** — a birth month from 01 to 12.
- **BIS number** — issued by the Crossroads Bank to someone who is not in the
  National Register (month shifted by 20 or 40). Every eHealth service accepts
  it where a NISS is asked; a BIS holder usually has no mutualité.
- **Not a valid number** — the **NISS type** field flags a number that has
  neither shape.

:::{admonition} The NISS is required for agreements
:class: warning

Without a NISS, agreements (eAgreement) cannot be sent. An insurability check
(MDA) can still be made with the **Insurance Member Code**: the mutuality then
answers with the NISS. You can create the resident without a NISS, but remember
to fill it in as soon as possible.
:::

The NISS identifies the **person** for life; the **ID Card Number** identifies
the **card**, which expires and is renewed. The admission file keeps both.

### Reading the eID card

Rather than typing the identity in, you can **read the resident's eID card**:
**Read eID Card** fills in the name, the date of birth, the gender, the
nationality, the place of birth and the **NISS** from the chip itself — no typo,
no transposed digit. The button is on the admission request and on
the person's record in the **Contacts** app; the card's number and expiry date
then show on the resident's record. See [Reading the eID card](lecture-eid.md).

## The mutualité (OA)

The **Health Insurance** field points at the resident's **mutualité** — the
federation, not one of its local contacts. Around it, the record keeps:

| Field | Purpose |
| --- | --- |
| **Code OA** | The 3-digit INAMI code of the mutualité: 1xx CM, 2xx neutral mutualities, 3xx Solidaris, 4xx liberal mutualities, 5xx MLOZ, 6xx CAAMI, 9xx HR Rail. |
| **Insurance Member Code** | The resident's membership number with the mutualité. |
| **Holder Code** | The holder's code for billing, when it differs. |
| **BIM Status** | Beneficiary of increased intervention. |
| **Insurance Regime** | **Standard** (Belgian mutualité), **INIG** (war invalid), **CEE** (European institution), **Fedasil** (asylum seeker), **Foreign / cross-border**, **Private insurance / revalidation**. |

:::{admonition} Special insurance regimes
:class: note

A resident under a non-standard **Insurance Regime** is left out of the MDA
batches, and MDA never overwrites their **Health Insurance**: MyCareNet would
otherwise return a standard Belgian mutualité for a resident actually covered by
INIG, CEE or Fedasil.
:::

### Checking insurability (MDA)

Before billing, check that the resident is properly insured:

1. Open the resident record, or the month's billing period.
2. Run the MDA check (MyCareNet/WalCareNet insurability): **Verify
   Insurability** in the header of the record — shown once the NISS or the
   **Insurance Member Code** is filled in — or **Check MDA** on the period, for
   every resident at once.
3. WideCare automatically updates the **Health Insurance** and the **BIM
   Status** where applicable.

The **MDA** smart button on the record lists the resident's past requests.

When the mutuality reports a **palliative status**, WideCare ticks **Palliative
Care** in the resident's **Wishes** tab, with its start date, and leaves a note
in the thread. It only ever ticks the box: a status the mutuality no longer
reports does not untick it, and a date typed by the team is kept.

See [Insurability (MDA)](ehealth/mda.md). When a **CPAS** pays for the resident,
the invoice can be addressed to it — see [CPAS coverage](cpas.md).

## The sectors: MR, MRS and short stay

The **Stay Type** of a Belgian stay is the sector the home is accredited for:

- **MR** — maison de repos;
- **MRS** — maison de repos et de soins, which only takes Katz categories **B
  and above**;
- the day care centre (CSJ), when the home runs one — see
  [Day care centre (CSJ)](centre-de-jour/index.md).

A **short stay** (court séjour, 90 days at most) is not a sector: it is a
modality of an **MR** bed, carried by the **Short stay** box. At admission,
WideCare offers it as **CS** beside MR and MRS, and turns it into an MR stay
with the flag ticked. It has its own AViQ pseudo-codes (123214 to 123516), its
own forfait, and the "Court Séjour OUI" toggle on the Annexe 7. WideCare refuses
the flag on any other sector.

The record of the resident counts the short-stay days of the calendar year, those
spent in other homes included. From 15 days left, the resident's card reads
**Short stay ending** and a to-do asks to plan the long stay; past the limit, it
reads **Short stay over 90 days**.

:::{admonition} MRS and the Katz category
:class: warning

WideCare refuses to **put or keep a stay in MRS** for a resident assessed at O
or A — at admission and at transfer time. A room change is refused too: **Internal Transfer** to MR is the way out. The
banner on the record and the **MRS → MR** badge flag the resident until the
transfer is entered — see [The Katz assessment](katz.md).
:::

## The Katz category on the record

The resident's record shows the **Katz category** (O, A, B, C, Cd, D) as a
badge, next to the stay type. It is the category declared to the mutualité for
the INAMI dependency allowance.

A resident without a validated Katz has **no category**: no INAMI allowance is
billed for them until a Katz is validated. Scoring, renewal and worsening are
described in [The Katz assessment](katz.md); the allowance itself in [The INAMI
dependency allowance](forfait-inami.md).

## Other Belgian buttons on the record

Depending on the modules installed, the record also carries:

- **Find in the Health Directory**, under the attending physician: looks the
  doctor up in the eHealth directory — see [Health Directory and
  CoBRHA](ehealth/annuaire-sante.md);
- the **Voting certificate** tile, on the **Documents** tab — see below;
- the **Consent** smart button: the resident's consent to share health
  data — see [eHealth consent](ehealth/consentement.md);
- the **MediPrima** smart button: the medical card a CPAS granted — see [CPAS
  coverage](cpas.md);
- the **eFact** smart button, next to the invoices: the resident's lines claimed
  from the mutuality, for those who bill — see [eFact](ehealth/efact.md).

Validated assessments — Katz and the geriatric scales alike — cannot be deleted:
health data must be retained under the GDPR and the INAMI rules.

## The voting certificate

When the resident's health keeps them from going to vote, their attending
physician certifies it. On the record, **Documents** tab, click **Voting
certificate**. WideCare prints the certificate with the names of the physician
and of the resident; the physician dates, signs and stamps it.

The record must name an **Attending Physician**, otherwise WideCare asks for one
first. It prints in French or in Dutch, following the resident's language.

## Annexes at admission and transfer

The stay has two dates. The **stay start date** starts the accommodation
billing; the **Admission Date** is the start of the **INAMI intervention** — the
"date d'entrée" of the Annexe 7, from which the forfait is paid.

| Event | What WideCare prepares for the mutualité |
| --- | --- |
| **Start of the stay** | The **admission eAgreement** (Annexe 7), when the NISS is present. A return within 30 days with the same bed type and the same Katz category needs none: the existing agreement still applies. |
| **Room change** | Nothing: the INAMI intervention stays continuous, the Admission Date is unchanged, no new agreement is requested. |
| **Internal transfer (MR ↔ MRS)** | An end-of-stay notice (**Annexe 11**) then a new request (**Annexe 7**); the Admission Date moves to the transfer date. |
| **Worsening of dependency** | The agreement update (**Annexe 10**), with the new Katz assessment. |
| **Absence / hospitalization** | The forfait is adjusted, and an eHealth notification (**Annexe 11**) can be generated. |

The **Stay Type** is read-only once the stay has started: a bare edit would
produce no document for the mutualité. The **Internal Transfer** button is then
the only way to change sector — see [Internal transfer (MR ↔ MRS)](ehealth/eagreement-transfert.md).

## What's next

- [The Katz assessment](katz.md) — scoring, category and renewal.
- [Insurability (MDA)](ehealth/mda.md)
- [Agreements (eAgreement)](ehealth/eagreement.md)
- [Internal transfer (MR ↔ MRS)](ehealth/eagreement-transfert.md)
- [The INAMI dependency allowance](forfait-inami.md)
- [Reading the eID card](lecture-eid.md)
- [The billing journey](parcours-facturation.md)
- [Manage a resident](../residents/gerer-un-resident.md)
