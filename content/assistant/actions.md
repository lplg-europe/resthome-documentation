---
modules: [ai_base, ai_healthcare_accommodation]
howto_auto: true
sectors: [mr, csj, rs, gp]
---

# Actions and dictation

:::{rh-description}
Ask WideCare AI to do something: it prepares the record from what you say or type, opens a screen or a resident's file, and you check the card before anything is created.
:::

:::{rh-faq}
Does the assistant create records by itself?
: No. It prepares a card with what it understood; nothing is created until you click **Create** on the card.

How do I dictate to the assistant?
: Click the microphone next to the question field, speak, then click it again to stop. The text appears in the field, ready to send.

Can the assistant open a screen for me?
: Yes. Type « open the planning » or « open the file of Mrs Dupont »: the screen or the file opens when one matches, otherwise the assistant proposes the closest ones.
:::

Besides questions, WideCare AI takes requests: « add a new admission request,
Mr Roger Dubois, coming from the hospital, his daughter's phone is… ». It
recognises a request, prepares the record and shows it on a **card** that you
check.

## 1. Say or type the request

1. Open the assistant from the top bar.
2. Type the request, or click the microphone and say it: **Listening… click
   the microphone to stop.** The text appears in the field.
3. Send it.

A question (« how do I… ») always goes to the documentation; a request
(« add… », « can you… ») prepares a card. When a request gives no detail yet —
« can you create an admission request? » — the assistant answers **Yes.** and
your next sentence fills the card.

## 2. Check the card

The card shows the fields it filled, from what was said only: a field nobody
mentioned stays empty. **Other fields** shows the rest. Under the card, a line
says who read the sentence — the house's engine, or simple rules — and asks you
to check before creating.

- Correct or complete any field on the card.
- Click **Create** (or **Ctrl + Enter**): the record is created with your
  rights, and the card shows **Created:** with a link to it.
- **Discard** drops the card.

![The card of a new admission request filled in from one sentence, with Create and Discard](../assets/screenshots/assistant/actions-01-demande.webp)

## What you can ask for

- **New admission request** — the person, where they come from, who to call.
- **New rooms** — « add rooms 500 to 505, second floor, double ».
- **Rename rooms** — « rename room 12 to 112 ».
- **Change room** — « move Mrs Colin to room 204 on Monday »: the room change
  opens filled in.
- **A document to file** — see [Documents dropped in the
  assistant](documents.md).

Only what your rights and your applications allow is offered. The rooms can
also be asked for in your own words when **The engine reads the database** is on:
see [Questions about your data](donnees.md).

## Open a screen or a file

Type or say « open… » with the name of a screen or a person:

- « open the planning » opens that screen from your menus;
- « open the file of Mrs Dupont » opens the resident's record, or the open
  admission request of a future resident.

When several screens or files match, the assistant lists them (**Several files
match. Which one?**); when none bears the exact name, it proposes the closest
ones. Nothing opens that your rights do not allow.

## Dictation

Dictation uses the microphone of your computer or tablet. The browser asks
once to allow it for WideCare. Depending on the settings, the speech is
transcribed on your computer or by the house's engine; it is never sent outside
the house's network or the European Union.

## Learn more

- [WideCare AI assistant](index.md)
- [Questions about your data](donnees.md)
- [Documents dropped in the assistant](documents.md)
- [Admit a resident](../admissions/admettre.md)
