---
modules: [l10n_health_be_work_entry_sd_worx]
howto_auto: true
sectors: [mr, csj, rs, gp]
---

# Export of the work entries to SD Worx

:::{rh-description}
Export the work entries of a month to SD Worx, the social secretariat: the identifiers to fill in once, the export from the list of work entries, the file and the reasons an export is refused.
:::

:::{rh-faq}
How do I export the hours of the month to SD Worx?
: Open **Employees → Work Entries**, select the work entries of the month, then **Actions → Export to SD Worx**. The browser downloads the file SD Worx imports.

Why is the export refused?
: A message lists everything missing at once: a company or an employee without SD Worx identifier, a work entry type without SD Worx code, a work entry in conflict, a selection over several months.

Do I have to select every work entry of the month?
: No. The selection says which employees and which month: the file takes all their work entries of that month, ticked or not.
:::

When the payroll is done by **SD Worx**, WideCare exports the work entries of a
month in the text file SD Worx imports: one line per employee, day and SD Worx
code, with the hours in hundredths.

## 1. Fill in the identifiers once

| Where | Field | Rule |
|---|---|---|
| The company (**Settings → Companies**) | **SD Worx Company ID** | The affiliation number, 7 letters or digits. |
| The employee, **Payroll/Planning** tab | **SD Worx Employee ID** | 7 letters or digits; a shorter number gets its leading zeros. Two employees of the same company cannot share it. |
| The work entry type | **SD Worx Code** | 4 letters or digits. |

The usual Belgian work entry types come with their SD Worx code (attendance
`7010`, paid time off `T010`, sick time off `T900`…), and so do most premium
hours (Saturday `7011`, night `7012`, Sunday `7014`, public holiday `7015`,
Sunday or public holiday at night `7016`, evening `7030`). The morning premium
hours come without a code: type it on their work entry type, or an export that
holds morning hours is refused. Check the codes with your social secretariat:
**Employees → Work Entries → Work Entry Types**, a menu that comes with the
work entries from attendances, shows the **SD Worx Code** column. A type the
house creates gets its code by hand.

## 2. Export the month

1. Open **Employees → Work Entries** (the list of work entries).
2. Filter on the month and select the work entries — those of the employees to
   send. An archived employee is hidden by the **Active** filter: remove it to
   include them.
3. Click **Actions → Export to SD Worx**.

The browser downloads `SD.<last day of the month><time>.txt`. The file takes,
for each employee selected, **all their work entries of the month**, ticked or
not.

![The work entries of the month, ticked, and the Actions menu open on Export to SD Worx](../assets/screenshots/export-sdworx/actions.webp)

## The file

- For each employee, each calendar day of the month covered by their contract:
  one line per SD Worx code with its hours, or a line of zeros on a day without
  any work entry.
- Hours in hundredths, truncated: `0750` is 7.50 h.
- Work entries cancelled or archived are left out.
- One file per company identifier; a branch without identifier takes that of
  its parent company.

## When the export is refused

One message lists everything to fix:

- a selection over several months;
- a work entry in conflict or without type;
- several company identifiers in the selection;
- a company, an employee or a work entry type without identifier or code;
- the same SD Worx identifier on two employees of the same company.

## Going further

- [Premium hours](../planning/heures-a-supplement.md)
- [Work entries from attendances or shifts](../planning/prestations-presences.md)
