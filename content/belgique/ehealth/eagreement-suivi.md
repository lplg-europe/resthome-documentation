---
modules: [l10n_health_be_eagreement_light, l10n_health_be_perdiem_ehealth]
howto_auto: true
sectors: [mr, csj]
---

# Following a request: deadlines and decision

:::{rh-description}
What happens after an eAgreement Light request is sent: the two acknowledgement levels, the legal sending deadline, the 15-day tacit agreement, how to record the insurer's paper decision in WideCare, and its electronic decision with eAgreement Light v2.
:::

:::{rh-faq}
Does the insurer's decision come back electronically in eAgreement Light?
: Not by default. Electronically you only receive an acknowledgement (TAck) or an electronic reject; the medical advisor's actual decision — acceptance or refusal — arrives **on paper**, and you record it in WideCare with the "Paper Decision Received" button. With the **eAgreement Light v2** setting (phase 2, from 1 April 2027), the decision also comes back electronically.

What is the difference between "Sent (platform)" and "Awaiting the OA"?
: "Sent (platform)" means the broker accepted the message: it is on its way, but you have no proof yet that the insurer received it. "Awaiting the OA" means the legal acknowledgement came back — you now have proof of receipt, and you are waiting for the insurer's decision.

How long do I have to send an eAgreement request?
: 14 calendar days from the resident's admission in Wallonia, 7 in Brussels: the federated entity of the stay's approval decides. WideCare computes the deadline and flags the request when it approaches or passes. The send is never blocked — a late request can still be regularised on a later invoice.

What happens if the insurer never replies?
: After 15 days without a response, the agreement is considered **tacitly granted** under the applicable regulation. WideCare tracks the deadline and lets you record the outcome as "Tacit agreement" — with the same effect as an acceptance.

The status says "Rejected" — is that a refusal?
: No. "Rejected" is an **electronic** reject: the insurer's system refused the message itself (a structural or data problem), usually within 48 hours. A "Refused" is the medical advisor's decision. A reject is fixed and resent; a refusal is contested.
:::

Sending an [eAgreement request](eagreement.md) is not the end of the story. This
page covers everything that happens next: what comes back electronically, the
two regulatory deadlines to watch, and how to record the insurer's decision.

:::{admonition} The essential asymmetry
:class: important

By default, in eAgreement Light, **only acknowledgements and rejects travel
electronically**. The medical advisor's decision — the one that grants or
refuses the allowance — arrives **by post**: you record it by hand, and the
software then does the rest. With **eAgreement Light v2**, the decision also
comes back electronically (see below).
:::

## The two acknowledgement levels

The request status follows what actually came back, which is why there are two
steps rather than one.

| Status | What it means | What you have |
|---|---|---|
| **Sent (platform)** | The broker accepted the message. | It is on its way. **No proof** the insurer received it. |
| **Awaiting the OA** | The legal acknowledgement came back. | **Legal proof of receipt** by the insurer. |

The first acknowledgement is a **transport** receipt from the broker — useful,
but with no legal value. The second is the **legal** acknowledgement: signed
proof that the recipient received your message. It is the one that starts the
tacit-agreement clock.

The **Check Response** button, available while the request is
**Sent (platform)** or **Awaiting the OA**, asks the platform whether anything
new has arrived. There is no waiting period to respect on your
side: if you ask too often, the platform itself replies with a *"please wait"*
message that WideCare shows you plainly.

:::{admonition} If the acknowledgement comes back negative
:class: warning

A negative acknowledgement (**TAck KO**) means the message was **not** accepted.
A banner appears on the request with the reason returned. This is not a refusal
of the allowance — it is a transport failure: correct what is reported and send
again.
:::

## Deadline 1 — sending, counted from admission

Regulation gives the institution **14 calendar days from the resident's
admission** to transmit the request in Wallonia, and **7 days** in Brussels.
WideCare computes the deadline from the admission date and shows a status:

| Status | Meaning |
|---|---|
| **Deadline OK** | You are within the window. |
| **Send quickly (D-3)** | Three days or fewer remain. |
| **Deadline exceeded** | The window has closed. |

From three days before the end of the window, a to-do reminds you to send the
request.

:::{admonition} The send is never blocked
:class: note

WideCare **informs, it does not forbid**: an exceeded deadline still lets you
send. A late request can be refused for lateness by the insurer, but a
regularisation on a later invoice remains possible. Sending late beats not
sending.
:::

## Deadline 2 — the reply: tacit agreement at 15 days

Once the insurer has acknowledged receipt, they have **15 days** to answer.
Beyond that, the agreement is **tacitly granted** under the applicable regulation — silence is
worth acceptance.

WideCare counts from the legal acknowledgement date, falling back on the send
date when no acknowledgement was recorded, and shows where you stand:

| Status | Meaning |
|---|---|
| **Deadline running** | The window is open, the insurer can still reply. |
| **Deadline expiring soon (D-3)** | Three days or fewer remain. |
| **Deadline expired — tacit agreement obtained** | The 15 days have elapsed with no reply. |

A **daily reminder** flags the requests entering their last three days and those
that have passed the deadline, so a tacit agreement is never left hanging.

:::{admonition} A tacit agreement still has to be recorded
:class: warning

Passing the deadline does not close the request on its own. Record the outcome
as **Tacit agreement** (below) so the allowance is billed and the agreement
carries a start and end date. Left in *Awaiting the OA*, it bills nothing.

In a day care centre, the daily check records the tacit agreement of an
admission request on its own, unless it would move the admission date.
:::

## Recording the insurer's decision

When the letter arrives — or when the tacit deadline passes — open the request
and click **Paper Decision Received**. The button is available while the
insurer's answer is awaited (**Sent (platform)** or **Awaiting the OA**), and on
a tacit agreement, to replace it with the letter that follows.

Three outcomes:

### Acceptance

The insurer grants the allowance. Copy from the letter:

- the **agreement number** printed on it — it also serves as the reference in
  case of dispute;
- the **start** and **end** of the agreement;
- the **agreed category** — which may differ from the one you requested;
- the **CT1/CT2 entitlement code**: pick the pair from the list, the two codes
  always go together.

For a readmission, the **Admission date decided here** is the first day the
resident counts as present again: the day of return, or the next day when the
day of return still counts as absent. The Annexe 7 prints the return as recorded
on the absence.

If the letter grants another admission date than the one the request submitted
(its **Admission date decided here**), tick **I confirm the new admission date**
under the agreement start: without it, WideCare refuses to record the decision.
The request then shows the **Admission date granted by the OA**, and the next
envois declare it. For an admission, the stay's admission date becomes the
granted date; the stay start, the absences and the invoices already issued keep
theirs. For a readmission, only the admission declared to the insurer changes:
the return recorded on the absence keeps its date. The days between the date
submitted and a later date granted are not covered: their forfait stays out of
the eFact, on the waiting list.

### Refusal

Record the **reason** as stated on the letter. It is required — a refusal
without a written reason cannot be contested later.

### Tacit agreement

The regulatory fallback when the 15 days elapsed with no reply. Same effect as an
acceptance; fill in the agreement dates and category as you requested them.

The request's **Regulatory start date** shows where the regulation starts the
agreement: on the day of admission when the request was sent within 14 days of
it (7 in Brussels), otherwise on the day it was sent.

### Common to all three

Whatever the outcome, also record:

- the **decision date** written on the letter;
- the **medical advisor** who signed it. Pick from those already registered on
  the resident's insurer, or create one inline — it is filed under that insurer
  so you only type it once;
- the **scanned letter** itself, as proof.

:::{admonition} The agreed category is what gets billed
:class: important

The insurer may grant a category **lower** than the one you requested. What is
recorded here is what is billed — not what you asked for. If the gap is not
justified, contest it with the insurer rather than correcting it by hand.
:::

## Correct, take back or cancel

| Button | When | What it does |
|---|---|---|
| **Correct & resend** | The request was refused or rejected. | Prepares the corrected request: see [Refusals and rejects](eagreement-refus.md). |
| **Revert decision** | A decision was typed in by mistake. | Clears the decision only; the request stays sent and waits for the insurer again. |
| **Cancel** | On a draft, or a request refused or rejected. | Takes the request out of the active lists; the insurer's answer stays on it. **Reset to Draft** reopens a cancelled request. |
| **Validate manually** | An agreement was granted outside WideCare, for example when the home starts. | Records the agreement without sending anything. Reserved to the users given that right. |

## The electronic decision (eAgreement Light v2)

From 1 April 2027 (phase 2), the insurer also sends its decision
electronically. Switch it on in **Settings → eHealth → eAgreement Light**: the
**eAgreement Light v2** setting is off by default. While it is off, an
electronic decision is not taken in: the request says so once, and the message
stays with the broker until you switch the setting on.

When it is on, WideCare reads the decision the next time it checks the platform
and records it itself:

| Decision | What WideCare does |
|---|---|
| **Refusal** | The request goes to **Refused**, with the insurer's PDF as the decision letter: the reason is on that PDF. |
| **Agreement** | The request goes to **Accepted** from its **Admission date decided here**, at the requested category. A banner and a to-do ask you to **Transcribe the OA letter**: type in the agreement number, the period, the category and CT1/CT2 from its PDF, or from its letter when it sent none. |
| **End of stay** | The insurer answers an end of stay too. The request stays **Transmitted** and shows *The OA agreed with this end of stay*, or *The OA refused this end of stay* with a to-do: read the reason on the PDF and correct the end of stay. Billing is not touched. |

![An admission request accepted electronically: the banner that says the letter is still to be transcribed, and the button that does it](../../assets/screenshots/ehealth/accord-a-transcrire.webp)

An electronic decision replaces a tacit agreement, as the letter does. If the
request already holds another decision, the electronic one is attached to it
but not applied; when it contradicts the recorded decision, a to-do
*Check the OA's electronic decision* asks you to compare it with the insurer's
PDF. On the request, **Decision received by** tells a paper letter from an
electronic decision.

## Further reading

- [Agreements (eAgreement Light)](eagreement.md) — creating and sending a request.
- [Signing the annexes](eagreement-signature.md) — before sending.
- [Refusals and rejects](eagreement-refus.md) — what to do with a negative outcome.
- [The Katz assessment](../katz.md) — the category that is requested.
