# Usage Burn Guard

Plan work against one Claude subscription's weekly usage meter. A **card** is one small job with a clear finish. Keep the queue in one chat and check the meter before starting another card.

Not affiliated with Anthropic, OpenAI or Google.

## The same week, two ways

| When | Before | With the guard |
| --- | --- | --- |
| Day 1 | Start several jobs in one long chat at high effort. Large command outputs pile up. | Put the jobs in a queue. Finish one routine card, check it, then pick the next. |
| End of day 3 | **100% used.** The weekly allowance is gone with four days to reset. | **35% used.** That projects to about 82% at reset. The 85% pace line leaves about 1.4 percentage points of room on the meter, so park the larger job. |
| Start of day 7 | Still waiting for the reset. | **72% used.** With 24 hours left, tackle the parked work in small cards and recheck the meter. |
| Day 7, 20 minutes before reset | Still waiting. | **99% used.** Save the next card and resume after reset. |

The numbers are illustrative. Count the days from your own weekly reset. See [research and sources](RESEARCH.md).

## Needs

Use Claude Code or the Claude app with a subscription that shows an all-model weekly usage meter. The plugin requires Claude Code. The optional calculator and tests require Python 3.

## Install the Claude Code plugin

1. Clone or download this repository and open Claude Code from the repository root.
2. Run `/plugin marketplace add ./`.
3. Run `/plugin install usage-burn-guard@ardenkeel-usage-burn-guard`, then `/reload-plugins`.
4. Run `/usage-burn-guard:usage-burn-guard` and give it the weekly percentage used and your next reset.

[Claude Code marketplace setup](https://code.claude.com/docs/en/plugins/create-marketplace)

The plugin adds one skill. It ships no hooks, connectors, or extra permission grants. The pacing check uses the meter readings you provide in chat and requires no project file access or shell commands. Claude Code uses your normal session permissions for any work you choose to do.

## Manual setup

- **Claude Code** — Copy [CLAUDE.md](CLAUDE.md) and [.claude/agents](.claude/agents) into your project root, keeping the directory structure. Merge the instructions if you already have a `CLAUDE.md`. The supplied file is both this repository's project instructions and a copyable template. Start Claude Code in your project and select Sonnet and medium effort with `/model sonnet` and `/effort medium`. Type `@agent-` to check for the three workers. [Subagent setup](https://code.claude.com/docs/en/sub-agents) · [Claude Code commands](https://code.claude.com/docs/en/commands)
- **Claude app** — Paste the planning, pacing, and context instructions from [CLAUDE.md](CLAUDE.md) into a chat or Project instructions. Choose Sonnet with medium effort when available. To delegate manually, open a separate chat with the worker's model and effort, give it only the card and its inputs, then bring back the short result. [App model and effort settings](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings)

| Worker | Model and effort | Use it for |
| --- | --- | --- |
| Clerk | Haiku · low | A mechanical lookup or an exact edit you can specify up front. |
| Routine worker | Sonnet · medium | A bounded fix or feature with a known check. |
| Builder | Opus · high | A hard multi-file change where design choices or tricky interactions affect the result. |

## Check your pace

Open `/usage` in Claude Code or **Settings → Usage** in the app. Record the all-model weekly percentage used and the next reset. When both tools use the same subscription, they draw from the same allowance, as do subagents. [Subscription usage](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan) · [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)

- **85% pace line.** With more than 24 hours left, aim to finish the week at 85% projected usage. At halfway, the line is 42.5% on the meter. If you reach the line, pause new cards and leave a short handoff.
- **99% stop line.** In the final 24 hours, use the remaining allowance in small cards and check the meter between cards. At 99% used or higher, save a handoff and wait for reset before starting another card. The 99% line is a manual rule for the actual meter reading.

Pick one small job from the queue and give it a completion check using the [card template](CARDS.md). See the [pacing guide](PACING.md) for the calculation and an example.

From the repository root, run `python pace.py 40 84` for a reading of 40% used and 84 hours left. The script reads only the two command-line numbers, prints locally, and makes no network calls. In the final 24 hours it shows the full remaining allowance. Apply the 99% stop line when deciding whether to start a card.

Run the calculator tests with `python -m unittest -v`.

## License

[MIT](LICENSE) · Copyright (c) 2026 Ardenkeel.
