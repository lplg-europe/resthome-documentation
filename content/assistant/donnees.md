---
modules: [ai_base, ai_healthcare_accommodation, ai_healthcare_medical]
sectors: [mr, csj, rs, gp]
---

# Questions about your data

:::{rh-description}
Ask WideCare AI about your own data: a count, a list, a chart, the summary of a resident's last days or a setting, with your rights and the button that opens the same figures in WideCare.
:::

:::{rh-faq}
Can the assistant see more than I do?
: No. It reads with your rights: what your user cannot open, it cannot read for you.

Does the assistant change a setting by itself?
: No. It shows a card with the current value and the new one; the setting changes when an administrator clicks **Yes, change it**.

Does the summary of a resident give advice?
: No. It reports what was recorded, with the dates. It neither interprets nor advises.
:::

WideCare AI also answers about **your** residents, rooms and figures. An
administrator switches this on in
[Where the assistant works](index.md).

## Ask for a figure, a list or a chart

Type the question as you would ask a colleague:

- « How many falls this month, by wing? »
- « Which residents have their birthday in December? »
- « What is the average age of the residents? »
- « Show me the occupancy rate since September. »

The answer comes with its **chart** when there is something to compare, and a
button that opens the same figures or the same list on screen, ready to filter
or export.

![The answer to « how many observations by type this month? »: a bar chart under the text and the button that opens the figures](../assets/screenshots/assistant/donnees-01-graphique.webp)

The assistant knows the screen in front of you. On a resident's record, « how
many falls did she have this year? » is about that resident. Go on with « and
last month? »: it keeps the thread of the conversation.

## Sum up a resident's last days

1. Open the resident's record.
2. Click **AI summary**.

The assistant sums up the last 7 days: observations, doses not given and cares
not done, by theme and with their dates. For another period, type it: « sum up
the last 14 days of Mrs Bianchi ».

![The summary of a resident's last seven days in the assistant's window, by theme and with the dates](../assets/screenshots/assistant/donnees-02-resume.webp)

## Give the assistant the house's instructions

A **skill** is a page of instructions the house writes on one subject: the
visiting hours, how a complaint is handled, who to call at night.

1. Open **AI → Agents → Skills** and click **New**.
2. Give it a name, and say **When to use it** in one sentence: the assistant
   reads that sentence to choose.
3. Write the **Instructions**.
4. In **Offered to**, choose groups to limit it to them; empty, it is for everyone.

The assistant reads the skill before it answers on that subject, and says under
the answer that it followed the house's instructions.

![A skill on the visits of the families: when to use it, its instructions and who it is offered to](../assets/screenshots/assistant/donnees-03-competence.webp)

## Read or change a setting

An administrator can ask how WideCare is set up — « how many questions a day are
allowed? » — and ask for a change: « set it to 300 ». A card shows the current
value, the new one and, when there is one, the warning of the settings screen.
**Yes, change it** applies it; **No** leaves it as it is. Typing « yes » or
« no » does the same.

![The card that proposes to change a setting: the current value, the new one, Yes, change it and No](../assets/screenshots/assistant/donnees-04-reglage.webp)

Passwords, keys and other secrets are never read out nor changed here.

:::{admonition} In Belgium
:class: rh-country rh-country-be

The assistant also answers about the house's approvals and eHealth certificates
— « until when is our certificate valid? » — and about the amounts claimed from
the insurers, month by month.
:::

## Learn more

- [WideCare AI assistant](index.md)
- [Actions and dictation](actions.md)
- [Agents and checks](agents.md)
- [Privacy of the assistant](confidentialite.md)
