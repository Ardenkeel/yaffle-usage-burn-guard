# Pace your weekly allowance

At the start of work, open `/usage` in Claude Code or **Settings → Usage** in the Claude app. Take the **all-model weekly percentage used** and the **next reset**. Count the hours to that reset. Repeat after an expensive card and before starting another when close to your line. [Claude Code usage command](https://code.claude.com/docs/en/commands), [Claude usage limits](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)

For a seven-day window, use:

```text
elapsed fraction = (168 − hours until reset) / 168
projected % at reset = weekly % used / elapsed fraction
```

Halfway through the week, 50% used matches the elapsed time and projects to 100%. At the same point, 40% used projects to 80%. These numbers assume the average rate so far continues. Early readings, rounded percentages, and uneven work can swing the projection. At the instant a new window starts, wait for some time to pass before projecting.

## Until the final 24 hours

Aim for an **85% projected finish**. At any checkpoint the line on the actual meter is `85 × elapsed fraction`. Halfway through the week that line is 42.5% used, so a reading of 40% leaves about 2.5 percentage points of room at that moment.

- **Below the line** — Start one small card that looks likely to fit. Recheck before committing to more work.
- **At or above the line** — Park new work, save the active card's state at a safe stopping point, and let time catch up. Record the card, what changed, the last check, the next action, and the latest usage and reset. If something must ship now, shrink it to the smallest necessary slice and recheck afterward.

## Final 24 hours

With 72% used, the meter has 28 percentage points remaining. Run one small card at a time and check the meter between cards. At the **99% stop line** on the actual meter, leave a short handoff and wait for the reset before starting another card. Keep an eye on any five-hour or model-specific limit throughout the week. Refresh both inputs after the weekly reset.

## Optional calculator

With Python 3, run this from the downloaded repo. Supply weekly percentage used and hours until reset. You can use a decimal for a partial hour.

```sh
python pace.py 40 84
```

```text
Used 40.0% with 50.0% of the week elapsed. Projected at reset: 80.0%.
85% pace line: 42.5% used now. Room to line: 2.5 percentage points.
```

The script uses only the two numbers you give it and prints its estimate locally. In the final 24 hours it shows the full remaining allowance. Apply the 99% stop line when deciding whether to start a card.
