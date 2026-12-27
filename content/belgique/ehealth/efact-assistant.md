---
modules: [ai_l10n_health_be_perdiem_ehealth]
howto_auto: true
sectors: [mr, csj]
---

# Rejections explained by the assistant

:::{rh-description}
On the eFact screens, WideCare AI explains why the mutuality rejected lines, resident by resident, and lists what it would reject before the send, each time with the button that fixes it.
:::

:::{rh-faq}
How do I find out why the mutuality rejected my eFact lines?
: On an eFact screen, open WideCare AI and ask « Why did the insurer reject these lines? ». The card gives, for each resident, the cause read in your data and the button that fixes it.

Does the assistant send my data to a language model for this?
: No. These checks are written rules applied to your database, with the rights of the person who asks.

Can I know before sending what the mutuality would reject?
: Yes. Ask « What would the insurer reject? »: the assistant reads the allowances of the last two months not yet sent and lists what would come back.
:::

When the mutuality rejects lines of an eFact envoi, the reject code alone rarely
says what to do. On the eFact screens, **WideCare AI** reads your data and says
it, resident by resident.

## 1. Ask why lines were rejected

1. Open an eFact screen — a batch, its lines, a settlement or an acknowledgment.
2. Open the assistant from the top bar. Under **Check in your data**, click
   **Why did the insurer reject these lines?**, or type the question.
3. The card lists each resident with the cause read in the database and the
   button that fixes it.

| Cause found | Button |
|---|---|
| No agreement request for the resident, or a request not sent yet | Create or open the agreement request |
| An agreement that starts too late, or for another category | Correct the line |
| A hospitalisation known to the mutuality and not recorded, or recorded on other dates | Record or open the hospitalisation |
| Otherwise | The official text of the reject code and its advice, with the envoi to open |

After a fix, the card reads the data again. It is kept in the conversation
without the names: **Run again** reads it anew.

## 2. Check before sending

Ask **What would the insurer reject?** The assistant reads the allowances of the
last two months not yet sent and lists, for each resident:

- a day billed without an agreement;
- a hospitalisation within billed days, or one the MDA reported and nobody
  recorded;
- a change of mutuality reported by the MDA;
- a missing NISS or mutuality.

Fix each line from its button, then send the envoi as usual — see
[Electronic invoicing (eFact)](efact.md).

## The agent

The agent **eFact rejects and pre-send checks** (**AI → Agents → Agents**,
delivered inactive) runs the same checks on a schedule and leaves a to-do on the
resident's record. See [Agents and checks](../../assistant/agents.md).

## Going further

- [eFact rejections](efact-rejets.md)
- [eFact checks](efact-controles.md)
- [WideCare AI assistant](../../assistant/index.md)
