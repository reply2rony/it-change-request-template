# IT Change Request — Guide

A starter guide for running an IT change request in a small IT team.
All examples are sample content only.

## 1. Request

- Write the change down before anything happens: what is changing,
  why, who asked for it, and when it should happen. If it is not
  written down, it is not a change request — it is a surprise.
- Give the change a category: Server, Network, Software, Security,
  Hardware, or Process. The category decides who assesses it.
- Say what "done" looks like. "Update the server" is not done;
  "the server is updated, restarted, and the service answers" is.
- Sample change IDs in this template are invented (for example
  CHG-001) — never use real system names or ticket numbers in a
  public file.

## 2. Assess

- Work out the impact: who is affected if the service stops, and
  for how long? A change that stops email for everyone is not the
  same as one that stops a single printer.
- Work out the risk: what could go wrong, and how likely is it?
  High impact plus high risk means a slower plan, a test first,
  and a rollback plan written down before the work starts.
- Write the rollback plan down. "We will fix it if it breaks" is
  not a plan. The plan says exactly how to undo the change, step
  by step, and who does it.
- Pick a change window — a time when the fewest people are affected
  — and tell the people who will be affected before the window, not
  during it.

## 3. Approve

- A named approver signs off before work starts. The approver is
  not the person who requested the change, and not the person who
  will do the work.
- Small, low-risk changes can be approved by the IT manager. High
  impact or high risk changes need a second approver, or a short
  change meeting — the cost of a bad change is always higher than
  the cost of the meeting.
- A rejected change is recorded as Rejected with the reason, not
  deleted. The record is how the team learns what not to try again.
- No approval, no change. An emergency fix that cannot wait is
  logged as an emergency change and reviewed the next working day.

## 4. Implement

- Do the change in the planned window, and only the change that
  was approved. A change window is not a chance to do extra work
  nobody approved.
- Record what actually happened — the real steps, the real time,
  and anything that went differently from the plan.
- Check the service works after the change. Test it the way a user
  would, not the way the person who made the change would.
- If it goes wrong, use the rollback plan. Rolling back is not a
  failure — it is the plan working.

## 5. Review

- After the change, confirm it did what it was meant to do, and
  close the request with the completed date. An open change request
  for a finished change is a log nobody can trust.
- Record anything learned: what took longer than expected, what
  the rollback needed, what to do differently next time.
- Look at the log regularly. If the same system keeps needing
  emergency changes, the system needs fixing, not more changes.
- Keep the completed log. When someone asks why a system is the
  way it is, the change log is the answer.

## A simple timeline

- **Before the window:** request written, impact and risk assessed,
  rollback plan written, approval recorded, users told.
- **During the window:** the approved change only, steps recorded,
  service tested after.
- **After the window:** request closed, lessons recorded, log
  reviewed.
