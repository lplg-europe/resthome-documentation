---
modules: [l10n_health_be_sam, l10n_health_be_medication]
sectors: [mr, csj]
---

# The SAM medication database

:::{rh-description}
SAM, the Belgian authentic source of medicines, in WideCare: a medicine found in SAM from Add a Treatment or from the catalogue, what the medicine record shows from SAM, Check in SAM, the catalogue without CNK and the tariff setting.
:::

:::{rh-faq}
What is SAM?
: SAM (Source Authentique des Médicaments) is the official Belgian medicines database, published by the FAMHP, the INAMI and eHealth. WideCare uses it to fill the house's medicine catalogue with reliable data: CNK code, active ingredient, ATC code, form, strength, manufacturer, official documents.

How do I add a medicine from SAM?
: In **Add a Treatment**, type its name or its CNK under **Medicine** and choose **Search in SAM**, the last line of the list. In the catalogue, **New** opens on **Find the medicine in SAM**. Pick the product, then its package: the whole record fills itself.

How do I add a product SAM does not list?
: Tick **Not in SAM: Typed In** on the new record: the form opens empty, for a preparation or a food supplement.

Why can't I change the CNK or the active ingredient of a medicine?
: Because they come from the SAM package the medicine was made from: they stay read-only, as SAM gave them. The name, the category and the particulars of the intake remain the house's.

Does SAM tell me the contraindications or the allergens of a medicine?
: No. SAM gives the identity of the package and the links to the SmPC, the leaflet and the BCFI page. Indications, contraindications, side effects and allergens are what the house records on the medicine.

Does WideCare keep a copy of SAM?
: No. WideCare asks SAM when it needs to, through the house's own eHealth connection: when a medicine is searched, with **Check in SAM**, and before a file leaves for the pharmacy. Only the names and codes of medicines leave the database, never resident data.
:::

**SAM** (Source Authentique des Médicaments, the authentic source of
medicines) is the official Belgian medicines database. In WideCare it is the
starting point of the house's [medicine catalogue](../medicaments/catalogue.md):
rather than typing a medicine in, you pick its **package** in SAM and the
record fills itself.

SAM installs itself with the Belgian pack and the Care app. WideCare keeps no
copy of it: each search asks SAM through the house's own eHealth connection,
and what SAM answers is written on the house's medicine. Without that
connection, nothing can be searched in SAM, and a product is typed in by hand.

## Settings

In **Nursing Care → Configuration → General → Settings**, block **SAM
medicines**, **Tariff** says which SAM price and reimbursement to read, and
which packages a search lists: *Public pharmacy* (the usual answer, a resident
staying an ambulatory patient of a public pharmacy), *Residential care*,
*Hospital* or *Ambulatory*.

## Find a medicine in SAM from Add a Treatment

In **Add a Treatment** (see [Treatments](../medicaments/traitements.md)), the
**Medicine** box looks for the name, the active ingredient or the CNK in the
house's catalogue as you type. Its last line, **Search in SAM**, asks SAM:

1. Type the name (three letters at least) or the CNK, then choose **Search in
   SAM**.
2. Pick the product, then its package: one per CNK, among those delivered
   under the **Tariff** of the settings. A CNK typed lists its packages
   straight away.
3. The package joins the house's catalogue, filled from SAM, and becomes the
   treatment's medicine.

Under the medicine, the window shows what a prescriber must see: the badges
(**▼ Additional monitoring**, **RMA**, **Narcotic**, **Specially regulated**,
**INN prescription required**, **Chapter IV**, **Chapter VIII**), the RMA key
messages, a supply problem or a medicine no longer commercialised. The **?**
next to **Medicine** gives the source of the data and the terms of its reuse.

A prescription line picks its medicine in the same box (see
[Prescriptions](../soins/prescriptions.md)), and a prescription read off its
PDF makes a missing medicine from SAM when the reading is sure enough.

## Add a medicine from the catalogue

1. Open **Nursing Care → Configuration → Clinical Catalogues → Medicine
   Catalogue** (medication manager), then click **New**.
2. In **Find the medicine in SAM**, type the name or the CNK (for example
   *dafalgan*).
3. Pick the product, then its package. The record fills itself: name, active
   ingredient, form, strength, category, CNK, ATC, manufacturer, prescription
   required, the narcotic, the glucose check of an insulin, what must not be
   crushed, and the links to the SmPC, the leaflet and the BCFI page.
4. Adjust what belongs to the house (the name, the category, the particulars
   of the intake), then save.

For a preparation, a food supplement or any product SAM does not list, tick
**Not in SAM: Typed In**: the form opens empty, to fill in by hand.

While the medicine is made from SAM, the identity of its package — **CNK
Code**, **Active Ingredient**, **Form**, **Strength**, **Manufacturer**,
**Prescription Required**, the SmPC and leaflet links — is read-only.

![A new medicine: the search in SAM by name or CNK, and the box for a product SAM does not list](../assets/screenshots/medicaments-sam/chercher.webp)

![The products SAM knows under that name, one line each](../assets/screenshots/medicaments-sam/resultats.webp)

![The packages of the product, with their size and their CNK: the first is already in the catalogue, the second is not](../assets/screenshots/medicaments-sam/conditionnements.webp)

## What the medicine record shows from SAM

Next to the name, badges show what the SAM obligations want seen at a glance:
**▼ Additional monitoring** (the black triangle), **RMA**, **Narcotic**,
**Specially regulated**, **INN prescription required**, **Chapter IV**,
**Chapter VIII**, **Cheap**, **Orphan drug**. Banners above the name announce a
**supply problem declared to the FAMHP** (with its expected end), a medicine
**no longer commercialised**, and the **RMA key messages**.

Once SAM has answered for a medicine, the **SAM** tab holds:

| Group | What it shows |
| --- | --- |
| **Identity** | SAM name and official name, pack size, SAM status, CTI-extended, form, route, delivery mode, AMP and VMP codes. |
| **Classification** | Substance, ATC code and description, BCFI class. |
| **Price and reimbursement** | Delivery environment, SAM public price, reimbursable or not, reimbursement category, patient fee (ordinary and preferential). |
| **Availability** | Commercialised, end of commercialisation, supply problem and its end. |
| **Synchronisation** | When SAM last answered, its version, **Unknown to SAM**, and the products under the same CNK. |
| **Regulatory information** | Delivery conditions, special regulation, INN prescription, black triangle, reimbursement chapters, cheap, orphan drug. |
| **Documents** | RMA material for professionals and for patients, DHPC, the link to report an adverse reaction. |

A CNK that SAM does not know is said in a banner at the top of the form. Below
the tabs, a note gives the source of the data, the version of SAM that answered
and when.

In the catalogue list, a medicine with a supply problem is shown in orange and
one no longer commercialised is greyed out. Filters: **Supply problem**, **No
longer commercialised**, **Without CNK**, **Unknown to SAM**, **Additional
monitoring ▼**, **Narcotics**, **Chapter IV**, **With CNK**.

![The SAM tab of a medicine: its official identity, its status and how it is delivered](../assets/screenshots/medicaments-sam/onglet.webp)

## Check a medicine in SAM

**Check in SAM**, at the top of the form of a medicine with a CNK, asks SAM
now what its CNK names, and writes the answer on the medicine. In the
catalogue list, tick several medicines and choose **Check in SAM** in the
actions menu. The files for the pharmacy ask SAM the same way before they
leave.

![The Check in SAM button at the top of a medicine, and the CNK code SAM recognises it by](../assets/screenshots/medicaments-sam/verifier.webp)

## The catalogue without CNK

A medicine without a CNK code cannot be found by a pharmacy. The Medicines
workstation shows a **Without CNK** smart button as long as such medicines
remain: it opens the catalogue with its **Without CNK** filter. Open each
medicine and pick its package in **Link to SAM**, or tick **Not in SAM: Typed
In** for a product SAM does not list.

## Key takeaways

- SAM is the **official Belgian medicines database**, the starting point of the
  catalogue.
- **Search in SAM**, in **Add a Treatment**, and **New** in the catalogue start
  with one search in SAM; the package fills the record and keeps its identity
  read-only.
- WideCare keeps **no copy of SAM**: it asks SAM through the house's eHealth
  connection, and **Check in SAM** reads a medicine again.
- The **SAM** tab shows price, reimbursement, availability and regulatory
  information, as SAM last answered.
- SAM carries **no clinical text**: indications, contraindications and
  allergens are the house's to record.

## Further reading

- [The medicine catalogue](../medicaments/catalogue.md)
- [Treatments](../medicaments/traitements.md)
- [Medication rules in Belgium](medicaments-regles.md)
- [The pharmacy link](medicaments-lien-pharmacie.md)
- [Care in Belgium](soins.md)
