# IT Change Request Template

A starter template for logging, assessing, approving, and tracking IT
change requests — a server update, a network change, a software
upgrade, a new device, or a process change. Every request is written
down before anything changes, so the team knows what is changing, who
approved it, when it happens, and how to roll it back if it goes
wrong. An undocumented change is the change that breaks something at
2 a.m. and nobody can explain.

> **Sample / Demo only.** Every change, person, date, and system in
> this repo is placeholder example content. It is a learning template,
> not a real change record. Adapt it with your own approval process,
> and never put real staff names, contact details, or internal system
> names in it.

## What's inside

| File | What it is |
| --- | --- |
| `it-change-request-template.csv` | Change request log template (sample rows) |
| `docs/change-request-guide.md` | How to run a change request, step by step |
| `docs/diagram.png` | Sample change request flow diagram (demo) |
| `scripts/change-summary.py` | Starter script: summarise the change log |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `it-change-request-template.csv` and replace the sample rows
   with your own changes. Keep the sample rows as a format reference
   or delete them.
2. Read `docs/change-request-guide.md` and work through the five
   parts: request, assess, approve, implement, and review.
3. Run the summary script to see the state of your change log at a
   glance:

   ```bash
   python3 scripts/change-summary.py it-change-request-template.csv
   python3 scripts/change-summary.py it-change-request-template.csv --as-of 2026-12-11
   ```

4. No change goes ahead without an approval recorded in the log. If
   it is not in the log, it did not happen — and if it did happen
   without a log entry, it is an incident, not a change.

## The five parts (in brief)

1. **Request** — write down what is changing, why, and who asked
   for it. A change with no reason is a change that should not happen.
2. **Assess** — what could break, who is affected, how long it takes,
   and how to roll it back. High impact plus high risk means extra
   care, not extra speed.
3. **Approve** — a named approver signs off before work starts. The
   person who wants the change is not the person who approves it.
4. **Implement** — do the change in the planned window, record what
   actually happened, and check the service works afterwards.
5. **Review** — after the change, confirm it did what it was meant
   to do, close the request, and record anything learned.

## License

MIT — see `LICENSE`.
