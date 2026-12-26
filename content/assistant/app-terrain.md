---
modules: [ai_base, ai_healthcare_mobile]
sectors: [mr, csj]
---

# WideCare AI on the phone

:::{rh-description}
WideCare AI in the WideCare app: ask what is left to do or how a resident is doing, and tell by voice what you did, for one resident or several, then record it after checking.
:::

:::{rh-faq}
Why do I not see WideCare AI in the app?
: An administrator has to switch on **In the field app**, and your user has to have the assistant.

Is what I dictate recorded by itself?
: No. Nothing is recorded until you check the card and record its ticked lines.

Can I report on several residents at once?
: Yes. Name them in the same sentence: each resident gets a card, and « OK » records them all.
:::

The [WideCare app](../soins-mobile/index.md) carries WideCare AI on every
screen: a question asked in the corridor, or a round told by voice.

## Open it

- **The flower** in the top bar of each screen, or the **WideCare AI** tile,
  opens the conversation.
- **Hold the +** of the bottom bar: a small card opens over the screen you are
  on and listens at once.

![WideCare AI on the phone: the flower in the top bar, the suggested questions, the field and its microphone](../assets/screenshots/assistant/app-01-accueil.webp)

## Ask about the day

Type your question, or tap the microphone and say it. The assistant answers
from the app's own lists, with your rights:

| Ask about | For instance |
|---|---|
| Your tasks | « What is left for me to do? » « What is late? » |
| The medicines | « Which medicines are still to give at noon? » |
| Drinks and meals | « Who has not drunk enough today? » « Who still has to be served? » |
| Stools and urine | « Who has had no stool for three days? » |
| A resident | « How is Mrs Bianchi doing? »: warnings, diet, cares and doses of the day, last notes |
| The house | « Who is in hospital? » « Which rooms are to be prepared? » |
| How to do something | « How do I record a fall? », answered from the documentation with its sources |

**Tap a line** to open it: the resident's drinks, the care to do. When you come
back, the lines are read again. Those already dealt with say **No longer in the
list**.

![The answer to « who has not drunk enough today? »: one line per resident, that a tap opens](../assets/screenshots/assistant/app-02-reponse.webp)

A first name is enough, even misheard: when several residents match, the
assistant asks which one.

## Tell what you did

Say it as you would to a colleague: « Anna Bianchi drank a 200 ml glass, then
she fell in her room, her left hip hurts, blood pressure 13 over 8 ». The
assistant prepares **one card per resident, one line per fact**:

| Told | What the line prepares |
|---|---|
| A dose | given, refused or not given with the reason, given earlier, or « as needed » within its limits |
| A care | done, refused, postponed, replaced by another one, or not planned |
| An observation | its type, the text and the places on the body |
| A fall | where, how serious, what was done, the witnesses |
| Vital signs | blood pressure, temperature, pulse, saturation, weight, blood sugar |
| Drinks, meals, stools and urine | the amount, the share eaten, the type |

![A card prepared from a dictated sentence: a drink, a fall and a blood pressure, with the question left to answer and the button to record](../assets/screenshots/assistant/app-03-fiche.webp)

1. Read the lines. Untick what should not be recorded.
2. Answer what is asked on a line, such as how serious the fall was. The
   assistant asks what you did not say; it does not guess it.
3. **Check or correct** opens a line to change its text, its type or the places
   on the body.
4. Tap **Record the ticked lines**, or say « OK »: the cards just prepared are
   recorded with your name. A card left open from an earlier sentence, or for more
   than ten minutes, is not: the assistant names it, and you record it on the card.
5. **Ignore** drops a card: nothing of it is recorded.

**Nothing is written** before that. Forgot something? Say more: a new card
replaces the open one of the same resident; the cards of the others stay. When two medicines or two cares could be the one you
mean, the line lets you choose.

## Without leaving the screen

**Hold the +**, speak, then tap to finish. The small card knows the screen
under it: on a resident's sheet, « she drank a glass » is about that resident.
Close it and you are back where you were, with the list up to date.

![The + in the middle of the bottom bar, to hold](../assets/screenshots/assistant/app-04-tenir-le-plus.webp)

![The small card opened over the screen: it listens and writes what you say](../assets/screenshots/assistant/app-05-il-ecoute.webp)

## Answer a care by voice

On a care, tap **Say what happened**: « done, a little out of breath »,
« she refused, too tired », « again this afternoon ». The answer sheet opens
filled in — done with a comment, not done with its reason, another care,
postponed. You check it and save it yourself.

![The sheet of a care, with the button Say what happened above the usual answers](../assets/screenshots/assistant/app-06-soin-a-la-voix.webp)

## Find an earlier question

**My conversations**, at the top, lists the questions of the last 30 days; only
you see them. Their cards can be read again, not recorded again. **New
question** starts afresh.

## Switch it on

An administrator opens **AI → Configuration**, block **Where the assistant
works**, and ticks:

- **In the field app** — WideCare AI in the app: questions on how to do
  something, and simple questions about the day;
- **The engine reads the day's data** — questions in your own words and the
  cards of what you tell. It needs a local server or Mistral.

The same people have the assistant as in the back office: see
[WideCare AI assistant](index.md).

## Learn more

- [WideCare AI assistant](index.md)
- [Privacy of the assistant](confidentialite.md)
- [WideCare app](../soins-mobile/index.md)
