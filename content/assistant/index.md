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
: Yes. The window says so, and every answer written by a language model carries the label **Written by AI** with the name of the model. It can be wrong: check an answer before acting on it.

Does the assistant give medical advice?
: No. It refuses any medical, care or pharmaceutical advice and refers you to the physician, the nurse or the pharmacist.

Does the assistant work without an internet connection or a paid service?
: Yes. Out of the box it searches the documentation shipped with it and returns the best passages with their links. A language model, when an administrator connects one, adds written answers, dictation and the reading of documents.

What happens when the daily limit of written answers is reached?
: The assistant falls back to the documentation search, which always answers.
:::

**WideCare AI** is the assistant of WideCare. It opens from the top bar of every
screen and does four things:

- it **answers** "how do I do this?" from the published WideCare documentation,
  with the pages it comes from;
- it **prepares a record** from what you say or type — an admission request,
  for instance — that you check and create yourself:
  see [Actions and dictation](actions.md);
- it **reads a document you drop** in the window and files it where it belongs:
  see [Documents dropped in the assistant](documents.md);
- it **checks your data** and explains what it finds, with the button that
  fixes it: see [Agents and checks](agents.md).

:::{toctree}
:hidden:

conversations
actions
documents
agents
confidentialite
:::

## Ask a question

1. Click the assistant's icon in the top bar, available to every user. The
   window opens with **How can I help?** and a few examples.
2. Type your question in plain words — the name of the screen or of the step
   works best.
3. Press **Enter** or click **Send**.

The window then shows the answer and, folded under it, its **Sources**: the
pages of the documentation it comes from, each with its link. When the
documentation does not answer, the assistant says so and lists the nearest
pages under **See also**: try other words.

An answer written by a language model carries the label **Written by AI**
with the name of the model. **Copy the answer and its sources** puts it on the
clipboard, with the same mention.

<!-- screenshot to add: WideCare AI window with a question, the answer, its Sources and the Written by AI label -->

Short replies — "thanks", "ok", "who are you?" — get an answer of their own,
without searching the documentation or counting towards the daily limit.

## Length of the answers and model

The button **Model, length of the answers, usage** at the top of the window
sets:

- the **length** of the answers: **Concise** (the essentials, in a few lines —
  the default), **Standard** (the steps, complete) or **In depth** (more
  passages read, every detail);
- the **Model** that writes the answers, among those the administrator offers;
  the house's model always reads the records and the documents;
- the **Usage today**: the calls of the day against the daily limit, yours and
  the house's, over 7 days, and the average time of a call.

A click outside the window or **Esc** reduces it to a round button at the bottom
right: the conversation is kept, and a blue dot shows when an answer arrives.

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
- **Model** — the engine's model; for a local server, **List the models
  installed** shows the ones it has. Several models can be offered in the
  window.
- **Written answers per day** — the limit for the whole database; beyond it,
  the assistant falls back to the documentation search.
- **Documentation index** — the documentation loaded; reload it after an update
  of the application.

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
- [Actions and dictation](actions.md)
- [Documents dropped in the assistant](documents.md)
- [Agents and checks](agents.md)
- [Privacy of the assistant](confidentialite.md)
- [Getting started](../premiers-pas.md)
