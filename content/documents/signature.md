---
modules: [healthcare_sign]
sectors: [mr, csj, rs, gp]
---

# Electronic signature

:::{rh-description}
Have documents signed with the Sign app of WideCare: templates made from a PDF,
signing by e-mail or on the spot, the signed PDF and its certificate.
:::

:::{rh-faq}
Who can send a document for signature?
: Whoever has the **User** or **Administrator** right of the **Sign** app. An
  administrator creates the templates, a user sends them.

Can a relative sign without an account?
: Yes. Each signer receives their own secret link: no account and no password
  are needed.

Can a document be signed on the spot?
: Yes, with **Sign now**: the signing page opens on your device, signer after
  signer, and nobody receives an e-mail.
:::

The **Sign** app gets a document signed online or on the spot: an agreement, a
consent, a form. You start from a PDF, say who fills in and signs what, and
WideCare keeps the signed copy with the proof of who signed, and when.

Menu: **Sign → Documents** (and **Sign → Templates**).

## Who may use it

The right is given on the user's account, under **Sign**:

- **User** — sends the templates and follows the documents they sent or have to
  sign.
- **Administrator** — also creates the templates, places their fields and sees
  every document of the home. The managers of the home have it.

## Prepare a template

1. Open **Sign → Templates** and click **New** (administrators).
2. Name it and add the **PDF**. A PDF protected by a password, or damaged, is
   refused.
3. Click **Edit fields**. Choose a role, then drag a field onto the page or
   click it: **Signature**, **Initials**, **Name**, **Email**, **Phone**,
   **Date**, **Text**, **Multiline text**, **Checkbox** or **Selection**.
4. Click **Save**.

The roles proposed are **Resident**, **Family member**, **Director**,
**Employee** and **Witness**. Others are added in **Sign → Configuration →
Roles**.

A new template takes the usual validity and reminders of the home, set in the
**Settings** app, **Sign** section; 0 means none.

## Send a document

1. Click **Send** on the template, **New** in **Sign → Documents**, or **Send
   for signature** on a resident's record.
2. Check the **Document name** and choose one **Signer** for each **Role**. From
   a resident's record, the resident is already filled in.
3. If needed, set **Sign one after the other**, **Valid until**, **Reminder
   every (days)**, **Copy to** and the message of the e-mail.
4. Click **Send**, or **Sign now** to sign on your device.

Each signer receives an e-mail with their own link, in their language. A signer
without an e-mail address receives nothing, and the history says so: add an
address, use **Sign now**, or copy their link from the **Link** column of the
**Signers** tab.

## On the signing page

**Start**, then **Next field**, lead from one field to the next. For a
signature, the signer chooses **Auto**, **Draw** or **Load**, then **Adopt &
Sign**. **Validate** records the signature; **Refuse** asks for a reason.

On the spot, **Next signer** then passes the device to the next person. Only the
sender and the administrators of **Sign** see it: another signer opens their own
page only.

## Follow the documents

**Sign → Documents** shows each document with its state: **Draft**, **To sign**,
**Signed**, **Refused**, **Canceled** or **Expired**. On a document, the
**Signers** tab shows who has signed, and when.

**Resend** sends the e-mail again and **Cancel** stops the request. Once sent,
the document itself no longer changes: only **Valid until**, **Reminder every
(days)** and **Copy to** do. For the rest, cancel it and send a new one. When a
signer refuses, the request stops and the sender is told, with an activity.

Once the document is sent, its **Audit trail** tab lists every event of the
request, with its date and its author.

:::{admonition} The link signs
:class: warning

Whoever holds a signer's link can sign in their name. Give it to that person
only.
:::

## The signed document

When everyone has signed, the PDF carries the entries and the signatures,
followed by a certificate: who signed, when and from where. It is e-mailed to
the signers, to the people in copy and to the sender. **Download signed** gets
it from the document.

On a resident's record, the **Signatures** button lists their documents. When
the document was sent from that record with **Send for signature**, a copy of the
signed PDF is also kept in the record's history. A signer who has a
portal account also finds **Signatures** there.

## What's next

- [The resident's documents](index.md)
- [Managing a resident](../residents/gerer-un-resident.md)
- [Notebook, documents and invoices](../portail-famille/carnet-documents.md)
