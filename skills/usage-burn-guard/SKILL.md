---
name: usage-burn-guard
description: Plan one work card at a time using the weekly meter on a single Claude subscription. Use when checking usage pace, choosing a worker, or deciding whether to pause until reset.
---

# Usage Burn Guard

Ask for the all-model weekly percentage used and the time until reset. The user can find them under `/usage` in Claude Code or **Settings → Usage** in the Claude app. Do the pacing check with the supplied readings and arithmetic. The check needs no file access or shell commands.

1. Accept a usage percentage from 0 to 100 and a time greater than 0 and up to 168 hours until reset. If the window just started, ask the user to check again after some time has passed. If the window just reset, ask for fresh readings.
2. Compute the elapsed fraction as `(168 - hours until reset) / 168` and projected usage at reset as `percentage used / elapsed fraction`.
3. With more than 24 hours left, set the pace line on the current meter to `85 × elapsed fraction`. Below that line, suggest one small card that looks likely to fit. At or above it, pause new cards and note where to resume.
4. In the final 24 hours, check the meter between small cards. At 99% used or higher, save a handoff and wait for reset before starting another card. Respect any session or model limit that applies.

Keep the queue and completion checks in the planning chat. Give each card one outcome, its scope and inputs, and an observable completion check. If delegating, choose Haiku at low effort for mechanical work, Sonnet at medium for bounded work, or Opus at high for work that needs deeper reasoning. Run one card at a time and verify the result before choosing the next.

Report the projection, the applicable line, the room on the meter, and the next action. If pausing, record the current card, what changed, the latest check, the next action, and the meter reading and reset.
