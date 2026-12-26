---
modules: [ai_base, ai_healthcare_accommodation, ai_healthcare_accommodation_billing]
sectors: [mr, csj, rs, gp]
---

# Agents and checks

:::{rh-description}
WideCare AI agents look through your data on a schedule or on demand, list what needs attention, give a to-do to the right person and offer the button that fixes it.
:::

:::{rh-faq}
Does an agent change my data?
: No. An agent reads and lists what it finds; it can leave a to-do on a record. Fixing is done by a person, with **Fix** on a finding, with that person's rights.

Does an agent use a language model?
: No. An agent applies written rules to your data. Nothing leaves the database.

Can I run a check from the assistant's window?
: Yes. On the screens it concerns, ask the check's question, or click it under **Check in your data**: the card lists what it finds, with the button that fixes each line.
:::

An **agent** is a set of checks that WideCare AI runs through your data — the
billing periods not invoiced, the admission requests left without follow-up, the
agreements nobody answered. It lists what it finds, leaves a to-do for the
right person, and offers the button that fixes each finding.

## The agents

**AI → Agents → Agents** lists the agents of the database, for the database
administrators. WideCare comes with agents for billing, admissions and
agreements, **delivered inactive**: an administrator activates the ones the
house wants.

On an agent:

- when it runs — **On demand**, **Every day** or **Every week**, with its
  **Next run**;
- **Runs as** — the user whose rights it reads with — and **To-dos for** — who receives the to-dos it leaves; empty, the person it runs as;
- the **Tools** tab — the checks it runs, each with a short explanation and,
  when time counts, a **Threshold (days)**.

A finding leaves **one** to-do, not a new one at every run. Someone only receives
to-dos about records that are in their own menus. The runs are kept 90 days.

![An agent: when it runs, whose rights it reads with, who receives its to-dos and its checks](../assets/screenshots/assistant/agents-01-agent.webp)

**Run now** runs it at once. **Runs** opens its past runs; **AI → Agents →
Runs** lists them all, each with its findings.

## Fix a finding

Each finding names the record and what is wrong. **Open** opens the record;
**Fix**, when the check knows the remedy, does it with your rights — opens the
request to send, the line to correct, the absence to record.

## Checks in the assistant's window

Some checks are also offered in the window, on the screens they concern, under
**Check in your data**. Ask the question or click it: the assistant reads your
data with your rights — no language model — and shows a card with one line per
finding and its button. The card is kept in the conversation without the names;
**Run again** reads the data anew.

![A check in the assistant's window: one line per finding, with its button](../assets/screenshots/assistant/agents-02-verification.webp)

You are offered only the checks of screens that are in your menus. Ask for
another one and the assistant says it is not in your menus.

:::{admonition} In Belgium
:class: rh-country rh-country-be

On the eFact screens, two checks explain the insurers' rejections and what they
would reject before the send: see
[Rejections explained by the assistant](../belgique/ehealth/efact-assistant.md).
:::

## Learn more

- [WideCare AI assistant](index.md)
- [Questions about your data](donnees.md)
- [Privacy of the assistant](confidentialite.md)
