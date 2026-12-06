---
modules: [healthcare_evaluation_template]
sectors: [mr]
---

# Evaluation templates

:::{rh-description}
Evaluation templates in WideCare: the house builds its own evaluation tools without code (sections, nine question types, mandatory answers, limits, questions shown after an answer, a score), then fills them in for a resident from the record, a care task or the WideCare app.
:::

:::{rh-faq}
What is an evaluation template?
: An evaluation tool the house builds itself, without code: a Montessori observation, a sleep grid, its own checklist. It is filled in for a resident like a scale and can give a score.

Who builds the templates?
: The managers of the care app, under **Nursing Care → Configuration → Templates → Evaluation Templates**. Care staff fill in the evaluations.

Where do I find the evaluations made on a template?
: Under **Nursing Care → Evaluations → Specific Evaluations**: **All**, then one entry per template. The resident's **Evaluation** tab lists theirs.

Is an evaluation on a template validated at the desk?
: No. **Finish** closes it: its answers can no longer be changed.

Can I delete a template that already has answers?
: No. A template that holds evaluations, a question or a choice already answered cannot be deleted. Duplicate the template, change the copy and archive the old one: its evaluations stay readable.
:::

Besides the scales WideCare provides (see
[Geriatric assessments](../residents/evaluations.md)), the house builds its
own evaluation tools as **evaluation templates**, without code. A template is
filled in for a resident like a scale: from their record, from a care task that
asks for it, or at the bedside in the
[WideCare app](../soins-mobile/evaluations.md).

## Build a template

Go to **Nursing Care → Configuration → Templates → Evaluation Templates** and
click **New**.

1. Name the template (for example *Montessori Observation*) and choose its
   **Responsible**.
2. Tick **Score** when the answers give points: the evaluation adds them up and
   shows the total, out of the most it could reach.
3. In the **Questions** tab, click **Add a section** to title a group of
   questions, and **Add a question** to write one. Drag the lines to order
   them; the copy icon duplicates a question.
4. In the **Description** tab, write what whoever fills it in reads first: when
   to use the tool, how to observe.
5. Click **Preview** to answer it as the care staff will.

<!-- screenshot to add: an evaluation template with its sections and questions -->

### The questions

A question opens in its own window: its wording, its **Question Type** and,
beside it, a picture of what it asks. There are nine types:

| Type | The answer |
|---|---|
| **Multiple choice: only one answer** | One choice among several |
| **Multiple choice: multiple answers allowed** | Several choices |
| **Multiple Lines Text Box** | A free text |
| **Single Line Text Box** | A short text |
| **Numerical Value** | A number |
| **Scale** | A value between a minimum and a maximum, with a label at each end and in the middle |
| **Date** | A date |
| **Datetime** | A date and an hour |
| **Matrix** | A table: one choice per row, or several |

- **Answers** — the choices, the rows of a matrix, the bounds and labels of a
  scale; on a scored template, the **Points** of each choice and whether it is
  **Correct**, or the **Correct Answer** of a number or a date, with its
  points.
- **Options** — **Mandatory Answer**; **Limits** between a minimum and a
  maximum (the length of a text, the value of a number, a date); **Shown
  After**: the answers of earlier questions that show this one (empty: always
  shown).
- **Description** — what to observe, how to ask the question.

A question placed before the answer that shows it is flagged: move it below
that answer, or it will be skipped.

### The score

On a template with **Score**, a choice is worth its points, negative for a
wrong answer; ticking **Correct** gives it 1 point when it had none. A number,
a date or a date and time scores when its correct value is given. The maximum
adds the best choice of each one-answer question, the positive choices of each
several-answers question and the points of the correct values; scales,
matrices, texts and hidden questions do not count. The evaluation shows its
score as *18 / 24 (75 %)*, and a finished evaluation keeps it when the
template's points change later.

### Preview

**Preview** opens the template as it will be filled in; the answers given there
are kept nowhere. **Check** says what **Finish** would refuse, and **Start
Again** clears the answers.

## Fill in an evaluation

On the resident's form, **Evaluation** tab, under **Specific Evaluations**,
click **New Evaluation**, choose the **Evaluation Template**, then click
**Start**. The same button heads **Nursing Care → Evaluations → Specific
Evaluations → All** and the entry of each template.

1. Answer the questions: each answer is saved as it is given. A question shown
   after a given answer appears once that answer is given.
2. Read the score, when the template counts one.
3. Click **Finish**. WideCare refuses a mandatory answer left empty or an
   answer outside its limits. Once finished, the answers can no longer be
   changed.
4. **Print** prints the finished evaluation.

An evaluation is never doubled: one begun earlier for the same resident and
template, and not finished, is taken up with its answers (**Continue** in the
resident's list). The statuses are **New**, **In Progress** and **Completed**.

<!-- screenshot to add: an evaluation on a template being filled in, with its score -->

## Plan an evaluation as a care

A care activity can ask for a template: tick its **Evaluation Template**
column in **Nursing Care → Configuration → Care Catalogues → Care
Activities**. WideCare provides one, **Specific Evaluation**.

- A care with such an activity names the **Evaluation Template** to fill in: in
  **Add a care**, on the care plan's lines and in care plan templates. See
  [Care plans](plans-de-soins.md).
- Its care task shows **Fill in**, which opens the evaluation; once filled in,
  **Filled in** opens it again. In the WideCare app, the task opens the
  template directly.
- Finishing the evaluation ticks the care that asked for it: the task it was
  opened from, or else the first one waiting for this template, even when the
  evaluation was started from the resident's record.
- The care plan's **Evaluations** button lists the resident's evaluations made
  on templates.

A template still asked for — by a care line that keeps planning it, an active
care plan template or a task planned today or later — cannot be archived.

## Follow up the answers

On the template's form, **Evaluations** and **Completed** list the evaluations
made on it, and **Answers** shows the answers of the finished ones, question by
question, as a list, a pivot table or a graph.

**Nursing Care → Evaluations → Specific Evaluations → All** filters on
**Completed** and **Not Finished**, and groups by template or resident.

## Change or retire a template

- Its wording, its choices and its points can change; a question that already
  has answers keeps its type.
- A template that holds evaluations, a question or a choice already answered
  cannot be deleted: duplicate the template and archive the old one. Its
  evaluations stay readable.
- An evaluation begun on an archived template can no longer be answered.

## Key points to remember

- The house builds its own evaluation tools without code: sections, nine
  question types, mandatory answers, limits, conditions and a score.
- An evaluation is filled in from the resident's **Evaluation** tab, from a
  care task or in the WideCare app; **Finish** closes it.
- Each template has its own entry under **Nursing Care → Evaluations →
  Specific Evaluations**.
- Nothing is deleted under the answers: duplicate and archive instead.

## Going further

- [Geriatric assessments](../residents/evaluations.md)
- [Evaluations in the WideCare app](../soins-mobile/evaluations.md)
- [Care plans](plans-de-soins.md)
- [Care configuration](configuration-soins.md)
