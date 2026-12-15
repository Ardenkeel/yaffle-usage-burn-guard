# Work one card at a time

Give each card one outcome and one check that can prove it. “Improve settings” is too broad. “Keep the chosen theme after refresh” has a finish you can see. Split a large job into independently checkable pieces and write down their order.

1. Read the [weekly meter](PACING.md) and choose the next useful card that fits.
2. Pick the smallest worker that can finish it. Use the clerk when the steps can be spelled out exactly, the routine worker when the approach is known, and the builder when the difficulty is deciding how several pieces should work together.
3. Send the card with the relevant file paths, snippets, or exact commands. Start one worker and wait for its result. Leave other cards queued.
4. The main chat checks the evidence against **Done**. If the result meets it, close the card. If the card is blocked, record the reason and the next action. If an upgrade is justified, hand the same card and the existing evidence to the next worker after the first stops.
5. Refresh the usage reading after expensive work or near the pace line. When pausing, finish the handoff so the next chat can pick up from the card.

## Copyable card

```markdown
## <one outcome>

- State — queued / active / blocked / done
- Goal — <one sentence>
- Scope and inputs — <specific files or material, plus any dependency>
- Worker — <clerk / routine-worker / builder> because <reason>
- Done — <one observable result and how to check it>
- Handoff — <what changed, check result, remaining blocker or next action>
- Usage at pause — <weekly % used and next reset, if relevant>
```

## Example

- **Goal** — Keep the selected theme after refresh.
- **Scope and inputs** — The settings component and its existing theme test.
- **Worker** — Routine worker because the app already has a preference store and a test pattern.
- **Done** — The focused test selects dark mode, reloads, and confirms dark mode is still selected.
- **Handoff** — Settings now write to the preference store. The focused test passed. The main chat verified the test covers reload and closed the card.
