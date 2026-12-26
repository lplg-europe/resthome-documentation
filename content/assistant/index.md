---
modules: [ai_base]
sectors: [mr, csj, rs, gp]
---

# WideCare AI assistant

:::{rh-description}
WideCare AI answers your questions from the WideCare documentation, prepares records from what you say or type, reads and files the documents you drop, and runs checks in your data.
:::

:::{rh-faq}
How do I ask the assistant a question?
: Click the assistant's icon in the top bar, type your question in plain words, then press Enter. The answer comes with the pages it is drawn from.

Is the assistant an artificial intelligence?
: Yes. The window says so when a conversation starts, and a copied answer says it was written by WideCare AI. It can be wrong: check an answer before acting on it.

Does the assistant give medical advice?
: No. It refuses any medical, care or pharmaceutical advice and refers you to the physician, the nurse or the pharmacist.

Does the assistant work without an internet connection or a paid service?
: Yes. Out of the box it searches the documentation shipped with it and returns the best passages with their links. A language model, when an administrator connects one, adds written answers, dictation and the reading of documents.

What happens when the daily limit of written answers is reached?
: The assistant falls back to the documentation search, which always answers.
:::

**WideCare AI** is the assistant of WideCare. It is in the **back office**, in the
top bar of every screen, and in the **WideCare app** on the phone. It does five
things:

- it **answers** "how do I do this?" from the published WideCare documentation,
  with the pages it comes from;
- it **answers about your data** — a count, a chart, a resident's last days:
  see [Questions about your data](donnees.md);
- it **prepares a record** from what you say or type — an admission request,
  for instance — that you check and create yourself:
  see [Actions and dictation](actions.md);
- it **reads a document you drop** in the window and files it where it belongs:
  see [Documents dropped in the assistant](documents.md);
- it **checks your data** and explains what it finds, with the button that
  fixes it: see [Agents and checks](agents.md).

On the phone, carers ask what is left to do and tell by voice what they did: see
[WideCare AI on the phone](app-terrain.md).

:::{toctree}
:hidden:

conversations
donnees
actions
documents
agents
app-terrain
confidentialite
:::

## Ask a question

The house's staff and the administrators have the assistant. An external
physician does not. Anyone else, an outside provider for instance, gets it when
an administrator gives their user the right **WideCare AI: ask the
documentation**. The assistant offers the checks and opens the screens of your
own menus only.

1. Click the assistant's icon in the top bar. The window opens with **How can I
   help?**, questions **About this screen** and a few examples.
2. Type your question in plain words — the name of the screen or of the step
   works best.
3. Press **Enter** or click **Send**.

![The assistant's window when it opens: questions about the screen, what it can do for you, the checks and the field](../assets/screenshots/assistant/index-01-fenetre.webp)

The window then shows the answer and, folded under it, its **Sources**: the
pages of the documentation it comes from, each with its link. When the
documentation does not answer, the assistant says so and lists the nearest
pages under **See also**: try other words.

**Copy** puts the answer and its sources on the clipboard. The copied text ends
with **Written by WideCare AI (artificial intelligence): check it before
acting.**

Under the answer, **Open…** takes you to the screen it speaks of, when it is in
your menus.

![A question, its answer in steps, the button that opens the screen and the sources unfolded](../assets/screenshots/assistant/index-02-reponse.webp)

Not sure what to ask? Type « what can you do? »: the assistant lists what it can
do here, for you.

Short replies — "thanks", "ok", "who are you?" — get an answer of their own,
without searching the documentation or counting towards the daily limit.

## Length of the answers and model

When a language model writes the answers, the button **Model, length of the
answers, usage**, in the question field next to **Send**, sets:

- the **length** of the answers: **Concise** (the essentials, in a few lines),
  **Standard** (the steps, complete — the default) or **In depth** (more
  passages read, every detail);
- the **Model** that writes the answers, among those the administrator offers;
  the house's model always reads the records and the documents;
- the **Usage today**: the calls of the day against the daily limit, yours and
  the house's, over 7 days, and the average time of a call.

![The panel under the field: the length of the answers and the usage of the day](../assets/screenshots/assistant/index-03-longueur.webp)

**Minimise**, a click outside the window or **Esc** turns it into a bubble at the
bottom right, with the chat bubbles: the conversation is kept, and a dot shows
when an answer arrives. **Expand** makes the window larger.

## Configure the assistant

System administrators open **AI → Configuration** (or the **Settings** app,
section **WideCare AI**):

- **Answer engine** — **Documentation search only** (the default: no key, no
  network), a **Local server (Ollama)** — recommended for health data — or a
  hosted engine (**Mistral**, in the European Union; **Groq** or **OpenRouter**,
  in the United States). An engine outside the house's network asks the
  administrator to confirm that it does not train on the data and that a data
  processing agreement is signed.
- **Key** — for a hosted engine, paste the provider's key and save, then test
  it. It is never shown again; delete it to go back to search only.
- **Model** — the engine's model; **List the models** shows the ones the
  engine has. Several models can be offered in the
  window.
- **Consumption** — how much a paid engine may cost: **None** (no paid engine is
  called), **Saving** (the default: a cheaper model, shorter exchanges) or
  **Full** (the best model). Choosing a level writes the number of answers a
  day — 50 for **Saving**, 200 for **Full** — which you can change.
- **Written answers per day** — the limit for the whole database; once it is
  spent, the assistant answers from the documentation.
- **Search by meaning** (local server only; on by default) — a question also
  finds its page in other words or another language. **Index now** prepares
  it.
- **Documentation index** — the documentation loaded; reload it after an update
  of the application.

![The settings of WideCare AI: the answer engine, the consumption and the number of answers a day](../assets/screenshots/assistant/index-04-reglages.webp)

### Where the assistant works

![The block Where the assistant works: one switch for each possibility, in the window and in the field app](../assets/screenshots/assistant/index-05-ou-travaille.webp)

In the same settings, the block **Where the assistant works** opens more to the
assistant. All are off by default. **Actions and dictation** shows the
microphone, the paper clip and the cards in the window: see
[Actions and dictation](actions.md). The four below need a local server or
Mistral:

- **The engine reads the database** — in the window, the assistant answers
  about what you may see, residents and rooms for instance, with your rights
  and names replaced by codes. It prepares cards that you confirm, such as new
  rooms or a change of room, and opens screens. An administrator can also ask
  about a setting: it changes only after **Yes, change it**. See
  [Questions about your data](donnees.md).
- **Figures and charts** (with the setting above) — ask for a count or a list:
  the chart is drawn under the answer, with a button that opens the same
  figures on screen.
- **Skills** (with the first setting) — the house's own instructions, written
  in **AI → Agents → Skills**. The assistant reads them before it answers on
  their subject, and says so under the answer.
- **Resident file summary** (with the first setting) — an **AI summary** button
  on the resident's record sums up the last 7 days: observations, doses not
  given and cares not done. It reports and never advises.

The same block holds **In the field app**: see
[WideCare AI on the phone](app-terrain.md).

**AI → Documentation** lists the sections the assistant searches, by language,
page and heading, with the link to each page. The assistant only proposes the
pages of the applications installed in your database.

:::{admonition} Privacy
:class: note

Names and identification numbers are removed from a question before it leaves
for a language model. Records, dictations and documents are only read by the
house's local server or by an engine in the European Union. See
[Privacy of the assistant](confidentialite.md).
:::

## Learn more

- [Conversations](conversations.md)
- [Questions about your data](donnees.md)
- [Actions and dictation](actions.md)
- [Documents dropped in the assistant](documents.md)
- [Agents and checks](agents.md)
- [WideCare AI on the phone](app-terrain.md)
- [Privacy of the assistant](confidentialite.md)
- [Getting started](../premiers-pas.md)
