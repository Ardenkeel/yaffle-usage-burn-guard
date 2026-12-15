# Research

This workflow uses one Claude subscription with an all-model weekly usage meter.

| Source | What it covers | How this workflow uses it |
| --- | --- | --- |
| Claude Code custom subagents | Files in `.claude/agents/` can define a subagent's prompt, model, effort, and tools. The subagent works in its own context and sends requests that count toward the same usage limits as the main conversation. | Give the smallest capable worker one active card and ask for a short result. [Custom subagents](https://code.claude.com/docs/en/sub-agents) |
| Claude model and effort controls | Claude Code provides model aliases and an `/effort` command. The app's model menu offers effort settings on supported models. Higher effort can consume usage faster. | Start the planner on Sonnet at medium effort, use Haiku for mechanical cards, and reserve Opus for work that needs deeper reasoning. [Model configuration](https://code.claude.com/docs/en/model-config) · [Claude Code commands](https://code.claude.com/docs/en/commands) · [Claude app controls](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Claude usage meters | `/usage` shows plan usage in Claude Code. The app's **Settings → Usage** shows weekly usage and reset time for plans with those limits. Claude and Claude Code usage on the same subscription shares the plan allowance. Depending on the plan, a five-hour or separate model limit can also apply. | Use the all-model weekly meter for pacing and check the other limits that apply to your plan. [Claude Code commands](https://code.claude.com/docs/en/commands) · [Usage settings](https://support.claude.com/en/articles/9797557-usage-limit-best-practices) · [Shared subscription limits](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan) |
| Claude Code memory and usage guidance | Anthropic recommends keeping `CLAUDE.md` concise, giving focused prompts, managing conversation context, and choosing a model suited to the work. | Name the inputs and completion check on each card, then bring back a short result. [Project memory](https://code.claude.com/docs/en/memory) · [Claude Code cost guide](https://code.claude.com/docs/en/costs) · [Claude usage best practices](https://support.claude.com/en/articles/9797557-usage-limit-best-practices) |
| Claude Code status line and Agents Statusline | Claude Code can provide weekly usage and reset time to a status-line script when those fields are available. Agents Statusline divides usage by the elapsed fraction of the window to project usage at reset. | The pacing check uses the same projection with a manual reading and applies it to deciding whether to start another card. [Status-line data](https://code.claude.com/docs/en/statusline) · [Agents Statusline](https://github.com/hybrid2102/agents-statusline) |
| ccusage | Summarizes token usage and estimated costs from local logs, including Claude Code activity. | Use the provider's weekly reading and reset as the inputs to the pacing check. [ccusage guide](https://ccusage.com/guide/) |
| RTK | Filters supported command output before the output enters the conversation. | Keep card results short and bring back only what the completion check needs. [RTK](https://github.com/rtk-ai/rtk) |

## What this repo adds

Check the weekly meter, pick one card with a checkable result, and assign it to the smallest worker that can finish it. If projected usage reaches 85% with more than 24 hours left, narrow or park the next card. In the final 24 hours, work in small cards and pause at 99% actual usage. The local calculator accepts two manually entered numbers from the meter. [Pacing guide](PACING.md)

Both thresholds are planning choices. The example week is illustrative. This project has no measured savings estimate.

## License

MIT permits copying, adaptation, and redistribution with the copyright and license notices. [MIT license](https://choosealicense.com/licenses/mit/)
