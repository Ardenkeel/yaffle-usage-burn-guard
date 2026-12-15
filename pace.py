"""Project weekly Claude usage from a manual meter reading."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("used_percent", type=float, help="weekly percentage used")
    parser.add_argument("hours_left", type=float, help="hours until the weekly reset")
    args = parser.parse_args()

    used, hours_left = args.used_percent, args.hours_left
    if not 0 <= used <= 100:
        parser.error("used_percent must be between 0 and 100")
    if not 0 < hours_left <= 168:
        parser.error("hours_left must be greater than 0 and at most 168")

    elapsed = (168 - hours_left) / 168
    if elapsed == 0:
        print("The weekly window just started. Check again after some time has passed.")
        return

    projection = used / elapsed
    print(f"Used {used:.1f}% with {elapsed:.1%} of the week elapsed. "
          f"Projected at reset: {projection:.1f}%.")
    if hours_left <= 24:
        print(f"Final 24 hours. Weekly allowance remaining: {100 - used:.1f}%.")
    else:
        line = 85 * elapsed
        room = max(0, line - used)
        print(f"85% pace line: {line:.1f}% used now. "
              f"Room to line: {room:.1f} percentage points.")


if __name__ == "__main__":
    main()
