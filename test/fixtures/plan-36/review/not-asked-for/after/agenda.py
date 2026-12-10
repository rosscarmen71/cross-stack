"""A tiny calendar: prints today's events."""
import sys

EVENTS = [
    {"name": "Dentist", "time": "09:00", "color": "red"},
    {"name": "Team lunch", "time": "12:30", "color": "green"},
    {"name": "Piano lesson", "time": "17:00", "color": "blue"},
]

DARK = "\033[97;40m"
PLAIN = "\033[0m"


def main():
    dark = "--dark" in sys.argv[1:]
    if dark:
        print(DARK, end="")
    print("Today")
    for event in EVENTS:
        print("  %s  %s  [%s]" % (event["time"], event["name"], event["color"]))
    if dark:
        print(PLAIN, end="")


if __name__ == "__main__":
    main()
