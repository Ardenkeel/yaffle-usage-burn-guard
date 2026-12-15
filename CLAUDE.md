# Working within one Claude allowance

## Main chat

- Use Sonnet at medium effort for planning and decisions. It has room to reason about scope and acceptance without paying for the deepest reasoning on routine planning turns. In Claude Code, select these with `/model` and `/effort`. In the app, use the model menu and select medium when offered.
- Keep the goal, queue, and acceptance decisions in the main chat. Write one card with a single outcome, its exact scope and relevant inputs, and one concrete completion check. Give the worker only that card and the context it needs.
- Choose the smallest capable worker. Use `clerk` for exact mechanical work, `routine-worker` by default, and `builder` when cross-file reasoning or uncertainty justifies it. Handle a trivial answer already in the conversation directly.
- Run one card with one worker at a time. Wait for its result, inspect only the evidence needed to accept it, and then choose the next card. If blocked, record the missing decision or evidence. Re-scope or escalate the same card only after the current worker stops.

## Pacing

- Ask for the all-model weekly percentage used and next reset at the start of work. Refresh it after a costly card and when nearing the line. Use actual meter readings.
- Project the week by dividing used percentage by the fraction elapsed. With more than 24 hours left, use an 85% projected finish as the line. At or above the line, pause new cards, record the latest state, and return when there is room. Below the line, use room on the smallest useful card and recheck after it.
- In the last 24 hours, work in small cards and check the meter between cards. At 99% actual usage or higher, pause new cards and resume after reset. Honor any shorter session or model limit throughout the week.
- When pausing, leave a handoff with the current card, what changed, what passed, what remains, and the next action. Include the meter reading and reset if they inform the restart.

## Context

- Search by name, path, or symbol. Open only the relevant sections and reuse what you have already read unless it changed or you need to verify it.
- Run the narrowest check that proves the card. Keep tool output quiet, retaining the exit status and relevant failure lines. Summarize large output.
- Keep replies and worker handoffs short. Give the result, evidence, and any blocker. Store durable decisions in the card or project notes so a fresh conversation can resume from a short handoff.
