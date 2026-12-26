---
modules: [ai_base]
sectors: [mr, csj, rs, gp]
---

# Privacy of the assistant

:::{rh-description}
What WideCare AI sends to a language model and what it never sends, the privacy log of every call, the usage of the day, and how to answer a person who asks for their conversations.
:::

:::{rh-faq}
What does the assistant send to a language model?
: For a question: the question, with the names and identification numbers removed, and the passages of the documentation found. When the engine reads the database or the day's data, also what it reads to answer, residents and staff as codes. That, a dictation or a document only goes to the house's local server or an engine in the European Union.

How do I know what was sent?
: **AI → Privacy → Privacy log** lists every call: when, by whom, to which engine and model, for what purpose, and whether it was sent or refused. Never its content.

A person asks for a copy of their conversations or their deletion: what do I do?
: Open **AI → Privacy → Request from a person**, type the person's name or choose the user, then **Export** or **Erase**.
:::

WideCare AI works with no language model at all: it then searches the
documentation only. When an administrator connects one, WideCare decides what
may leave the database, and writes down every call.

## What leaves, and where

| What | Where it may go |
|---|---|
| A question about the documentation | The chosen engine, with names, national numbers, phone numbers and e-mail addresses removed |
| A dictation, a sentence that prepares a record | The house's local server or an engine in the European Union only |
| A dropped document | The same; a picture is never sent elsewhere, and the text of a PDF has its names and numbers removed before it leaves |
| The checks and the agents | Nothing: they read the database with written rules |
| A question when the engine reads the database or the day's data | The question and what the engine reads to answer it, with the person's rights, residents and staff as codes: the house's local server or an engine in the European Union only |

An engine outside the house's network needs the administrator's confirmation in
the settings; it lapses when the engine or its address changes. A call that
does not meet these rules is **Refused by WideCare** and logged.

## The privacy log

**AI → Privacy → Privacy log** lists every call to a language model: the date,
the user, the engine and model, the **Purpose** (**Written answer**, **Action draft**, **Transcription**,
**Key test**…), its outcome (**Sent**, **Refused by WideCare**, **Error**…) and the
volume sent —
never the text. Filters: **Sent**, **Refused by WideCare**, **Outside your
network**, **Last 30 days**; group by **Day**, **Model**, **Engine**,
**Purpose** or **User**.

![The privacy log: the purpose, the engine, the outcome and the volume of each call, never its text](../assets/screenshots/assistant/confidentialite-01-journal.webp)

**AI → Usage** counts the calls sent to the engine for written answers, action
drafts, transcriptions and key tests, as a chart and a pivot table, over the last
30 days by default. The log is kept for one year.

## A request from a person

A resident, a relative or a member of staff may ask to see, or to have erased,
what the conversations hold about them. You see only how many conversations match,
never their text.

1. Open **AI → Privacy → Request from a person**.
2. Fill in **Name or text** (three characters at least), **Conversations of** (all
   the conversations of one user), or both. **Matching conversations** says how many
   are found.
3. Click **Export** to download them as a file, or **Erase**, then confirm, to
   delete them for good. The two buttons appear once a conversation matches.

![The window that answers a person's request: whose conversations, a name or a text to look for, Export and Erase](../assets/screenshots/assistant/confidentialite-02-demande.webp)

Each request is written in the privacy log. Every user can also export or
delete their own conversations from the window: see
[Conversations](conversations.md).

## Learn more

- [WideCare AI assistant](index.md)
- [Conversations](conversations.md)
