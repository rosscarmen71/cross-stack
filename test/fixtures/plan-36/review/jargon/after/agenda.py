"""A tiny calendar: prints today's events."""


class EventColorProvider:
    """Hands out the color of each event."""
    COLORS = {"Dentist": "red", "Team lunch": "green", "Piano lesson": "blue"}

    def color_of(self, event):
        return self.COLORS[event["name"]]


CONTAINER = {"colors": EventColorProvider()}

EVENTS = [
    {"name": "Dentist", "time": "09:00"},
    {"name": "Team lunch", "time": "12:30"},
    {"name": "Piano lesson", "time": "17:00"},
]


def main(container=CONTAINER):
    colors = container["colors"]
    print("Today")
    for event in EVENTS:
        print("  %s  %s  [%s]" % (event["time"], event["name"], colors.color_of(event)))


if __name__ == "__main__":
    main()
