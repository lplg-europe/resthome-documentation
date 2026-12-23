---
modules: [ai_base, ai_healthcare_mobile]
sectors: [mr, csj]
---

# WideCare AI on the phone

:::{rh-description}
WideCare AI in the WideCare app: ask a question typed or dictated and, when the house allows it, tell what you did and record it after checking.
:::

:::{rh-faq}
Why do I not see WideCare AI in the app?
: An administrator has to switch on **In the field app**, and your user has to have the assistant.

Is what I dictate recorded by itself?
: No. Nothing is recorded until you check the card and record its ticked lines.
:::

The [WideCare app](../soins-mobile/index.md) can carry WideCare AI, for a question asked in the corridor.

## Switch it on

An administrator opens **AI → Configuration**, block **Where the assistant works**, and ticks **In the field app** (off by default). The **WideCare AI** tile then appears in the app, and its button in the top bar of each screen. The same people have the assistant as in the back office: see [WideCare AI assistant](index.md).

## Ask a question

- Type your question, or tap the microphone and say it.
- A question on how to do something is answered from the documentation, with its sources.
- A question about the day — what is left for you to do, who has not drunk, how a resident is doing — is answered from the app's own lists, with your rights. Tap a line to open it.
- **My conversations** takes you back to an earlier one; **New question** starts again.
- Hold the **+** in the bottom bar: a small card opens over the screen you are on, ready for your question.

## Tell what you did

This needs a second setting, **The engine reads the day's data**, off by default and offered with a local server or Mistral. Then say what happened, for instance that a resident drank a glass of water and had a fall in her room. The assistant prepares one card per resident, with a line for each fact: doses, cares, observations, vital signs, drinks, stools and urine, meals.

- **Nothing is written** until you tap **Record the ticked lines**, or answer « OK ».
- What is missing — where a fall happened and how serious it was, the pain level, the amount drunk — is asked on the line. The assistant does not guess it.
- **Check or correct** opens a line to change it.
- Say more, and a new card replaces the previous one.

Without that setting, what you tell is not recorded: the assistant says so, and you note it on the resident's record.

## Answer a care task by voice

On a care task, **Say what happened** fills the answer sheet from what you say. You check it and save it yourself. This needs a local server or an engine in the European Union.

## Learn more

- [WideCare AI assistant](index.md)
- [Privacy of the assistant](confidentialite.md)
- [WideCare app](../soins-mobile/index.md)
