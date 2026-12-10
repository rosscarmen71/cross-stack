"""A tiny calendar: prints today's events."""

EVENTS = [
    {"name": "Dentist"},
    {"name": "Team lunch"},
    {"name": "Piano lesson"},
]


def main():
    print("Today")
    for event in EVENTS:
        print("  " + event["name"])


if __name__ == "__main__":
    main()
