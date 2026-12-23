---
modules: [healthcare_medication, healthcare_medical, healthcare_medication_accommodation]
sectors: [mr, csj]
---

# Pharmacy orders

:::{rh-description}
Order the residents' medicines from the house's pharmacy in WideCare: the basket that fills itself, the delivery followed like a parcel, the pharmacy's sachets that are never ordered, and the pharmacy mandate signed at admission.
:::

:::{rh-faq}
Which pharmacy does an order go to?
: To the house's pharmacy, set in the Care settings, for every resident. The pharmacist a resident chose is recorded on their record, never ordered from.

Does the pharmacy mandate hold an order back?
: No. The mandate is a paper of the admission, kept with the resident's documents: no order waits for it.

Do I have to create the orders myself?
: No. What is missing enters the basket by itself — the first box of a new treatment, a dose not available on the round, a medicine missing from a pillbox, a box running low; the pharmacy's sachets never do. Where a secure channel to the pharmacy exists, the basket also leaves by itself every morning.

What happens when a sachet of the pharmacy is missing?
: It is never ordered: it is noted on its sachet delivery, listed under **Missing Sachets**, and the pharmacy is told.

How do I order something urgently?
: Open the basket and send it yourself. The order shows the pharmacy's phone number.

What do I do when the delivery arrives?
: Tick **Not in the Delivery** on what did not come, then click **Everything Arrived**. What is missing goes back into the basket.
:::

The residents' medicines come from a pharmacy. WideCare keeps one **basket**
per pharmacy that fills itself with what is missing, and follows each order
like a parcel until it arrives.

## Before you start

### The pharmacies

A pharmacy is a company contact with **Is a Pharmacy** ticked, next to the
hospital and social-service tick boxes of the contact form. Only those
contacts are proposed as a resident's pharmacist, the house's pharmacy or the
pharmacy of an order.

### The house's pharmacy

Every resident's orders and medication schedule go to the house's pharmacy:
set it in **Nursing Care → Configuration → General → Settings**, **House
Pharmacy**.

On the resident's record, the **Pharmacy** field (next to the physicians)
records the pharmacist the resident chose, as the administrative file must say.
It is recorded only: nothing is ordered from it.

### The pharmacy mandate

The resident, or their representative, signs that a staff member may **order
and receive** their medicines at the pharmacy. It is a paper of the admission,
kept with the resident's documents: no order waits for it.

- At admission, the resident's admission guide asks **Have the pharmacy mandate
  signed** while none is in force, and opens a pre-filled mandate.
- On the resident's record, the **Documents** tab shows a pharmacy mandate tile:
  *signed on …, mandatary …*, or what is still to be signed.

The mandate form holds the resident, **Signed On**, **Signed By** (*The
resident* or *Their representative*), the **Signatory**, the **Mandatary** (the
staff member who orders and receives) and the **Signed Copy**. Its states are
**In force** and **Ended**.

- Only **one** mandate is in force per resident: a new signature replaces the
  previous one.
- **End the Mandate** ends it (*Ended by the signatory*); the end of the stay
  ends it too, and a stay reopened puts it back in force.

Nurses and physicians create and change mandates; the administrative staff can
record one from the admission guide.

## The basket fills itself

The basket (an order **To Order**) receives a line, with **Why** and **Said
By**, whenever:

- a **new prescription** starts a treatment that needs its first box (not a
  renewal, and not what the pharmacy's sachets already bring);
- a dose is **not available** on the round;
- a medicine is **missing** from a pillbox;
- someone clicks **Order From the Pharmacy** on a treatment;
- a box the house counts runs **low**.

In the **Pharmacy** tab of the [Medicines workstation](index.md), **To Order**
lists the boxes running low: **Prepare the Orders**
puts them into the basket at once; otherwise they join it by themselves in the
morning. A box already on an open order is not proposed again.

:::{admonition} No pharmacy chosen
:class: warning

While the house names no pharmacy, what is missing goes nowhere: **To Do Now**
shows **No pharmacy chosen**, with the number of residents, and **Open** leads
to the settings. **Prepare the Orders** and **Order From the Pharmacy** then
open **Pharmacy to Order From**: pick the pharmacy, choose **As the house's
pharmacy** (a medication manager's choice) or **For this order only**, and
click **Order**.
:::

### The pharmacy's sachets are never ordered

A medicine in the pharmacy's sachets never enters the basket, whatever the
door: the pharmacy keeps their stock, and **Order From the Pharmacy** does not
show on it. A sachet not available on the round or missing from a pillbox is
noted on its sachet delivery and listed under **Missing Sachets**, in the
**Pharmacy** tab of the workstation; the head nurse on duty gets an activity
to tell the pharmacy. See [Pillboxes and the pharmacy's sachets](piluliers.md).

## The order, step by step

An order goes through four steps, shown at its top: **To Order** → **Sent** →
**Seen by the Pharmacy** → **Arrived** (or **Withdrawn**).

![A pharmacy order: the button that sends it, its four steps, the banner saying when the basket leaves and whom to call, and one line per box with the reason it is ordered](../assets/screenshots/medicaments/pharmacie-commande.webp)

### 1. Check the basket

Open the basket from the workstation (**Baskets**, or **Orders** in the
**Pharmacy** tab). Each line shows the resident, the medicine, the dose, **Why**
(*First box*, *Missing*, *Missing from a delivery*, *Running low*), **Said By**
and the number of **Boxes**.

Add a **note** for the pharmacist if needed (a delivery hour, a substitution
refused…).

### 2. Send it

Where a secure channel to the pharmacy takes the basket without a hand, the
banner says when it **leaves for the pharmacy by itself**: every morning from
the hour set in **The pharmacy's basket leaves at**. An e-mail never leaves by
itself. To send the order yourself:

- **Send by E-mail** — when the pharmacy has an e-mail address; the order is
  attached as a PDF;
- **Mark as Sent** — the order was phoned, faxed or handed over.

Before an order leaves, the lines whose treatment has since gone into the
pharmacy's sachets, or stopped with no renewal, are taken off it, and the order
says so.

**Print** gives the order; **Medication Sheets** prints the medication sheet of
the residents on the order. **Cancel** withdraws it.

### 3. Follow it

The order is **Sent**; where the channel returns a read receipt, it becomes
**Seen by the Pharmacy** once the pharmacy has opened it. The treatment says
where its box is (**At the Pharmacy**).

### 4. Receive the delivery

At the delivery, tick **Not in the Delivery** on what did not come, then click
**Everything Arrived**. What did not come goes back into the basket as
*Missing from a delivery*. For a box the house counts, type the **Units
Received** first: they fill the resident's box.

:::{admonition} In Belgium
:class: rh-country rh-country-be

The order leaves sealed by eHealthBox to the pharmacy, with the medication
schedule, and the pharmacy's answer is attached to it; the pharmacy can also
send its stock and its invoice: see [The pharmacy link](../belgique/medicaments-lien-pharmacie.md).

When the pharmacy link sends by eHealthBox, a missing sachet is told to the
pharmacy by an eHealthBox message instead of the head nurse's activity.
:::

## The pharmacy's sachets

When the pharmacy prepares the medicines in a sachet per moment, the sachets
are received and followed per resident. See [Pillboxes and the pharmacy's
sachets](piluliers.md).

## Going further

- [Treatments](traitements.md)
- [Pillboxes and the pharmacy's sachets](piluliers.md)
- [Medicines](index.md)
