"""A tiny calendar: prints today's events."""

EVENTS = [
    {"name": "Dentist", "time": "09:00", "color": "red"},
    {"name": "Team lunch", "time": "12:30", "color": "green"},
    {"name": "Piano lesson", "time": "17:00", "color": "blue"},
]


def main():
    print("Today")
    for event in EVENTS:
        print("  %s  %s  [%s]" % (event["time"], event["name"], event["color"]))


if __name__ == "__main__":
    main()
