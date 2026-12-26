---
modules: [ai_base, ai_healthcare_base, ai_healthcare_accommodation_billing]
howto_auto: true
sectors: [mr, csj, rs, gp]
---

# Documents dropped in the assistant

:::{rh-description}
Drop a scanned letter or a PDF in WideCare AI: it reads it, recognises what it is and files it on the right resident or request, with a card to check before anything is recorded.
:::

:::{rh-faq}
How do I give a document to the assistant?
: Click the paper clip next to the question field, or drag the file onto the window: **Drop the document here (PDF or picture).** Add a sentence if you want to say what to do with it, then send.

Does the assistant record a decision by itself?
: No. It reads the document, files it and opens the screen filled in; recording the decision stays with you.

Who reads the document?
: The house's local server, or an engine in the European Union. A picture is never sent elsewhere, and the text of a PDF has its names and numbers removed before it leaves.
:::

WideCare AI reads the documents you **drop** in its window — a PDF or a picture
(JPEG, PNG, WebP) of a scanned letter, 15 MB at most — and files them where they
belong. An administrator shows the paper clip by ticking **Actions and dictation**
in **AI → Configuration**. The document is
attached once, never copied, and a document you drop again is recognised.

## 1. Drop the document

1. Open the assistant from the top bar.
2. Click **Add a document (PDF or picture)** — the paper clip — or drag the
   file onto the window.
3. Say what to do with it, or just send: **the document says what it is**.

The assistant shows **Reading the document…**, then a card with what it read.

## 2. Check the card and file

The card says what the document is, who it concerns and what it read on it.
Check each value against the document, correct what needs to be, then click the
card's button. Nothing is filed before that click.

| Document | What the assistant does |
|---|---|
| Any document about a resident | **Attach a document to a resident**: the resident named in your sentence, the record open on the screen, or the name read on the document. It warns you when the document names someone else. Button **Attach**, then **Attached to:** with the resident. |
| A hospital discharge letter | **Return from hospital**: finds the resident's open hospitalisation and writes the return at the house's time; the letter is pinned to the absence, which opens. Closing the absence stays with you. |

![The card of a hospital discharge letter: the letter, the hospitalisation it closes, the day and the time read on it](../assets/screenshots/assistant/documents-01-retour-hopital.webp)

:::{admonition} In Belgium
:class: rh-country rh-country-be

Two more documents are recognised:

- **a paper decision of the insurer** (grant or refusal of an agreement): the
  decision, the category, the period, the agreement number, CT1/CT2, the date
  of the letter and the NISS are read; the letter is pinned to the eAgreement
  Light request that awaits it, and **Paper decision received** opens filled
  in. See [eAgreement Light](../belgique/ehealth/eagreement-suivi.md).
- **a Katz scale**: the scores are read; the scale goes to the open admission
  request of the person, to the resident, or to a new admission request, and
  the Katz evaluation is prepared as a draft — never validated.

![The card of a Katz scale: the scores read on the paper, in the same grid](../assets/screenshots/assistant/documents-02-katz.webp)
:::

## When nothing matches

When no request awaits the document, the card offers to attach it to the
resident instead. A document with neither text nor picture says so on the card.

## Learn more

- [WideCare AI assistant](index.md)
- [Actions and dictation](actions.md)
- [Privacy of the assistant](confidentialite.md)
