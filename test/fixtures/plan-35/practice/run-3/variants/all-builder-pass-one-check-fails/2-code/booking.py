"""Booking: a small shop's opening hours."""


def open_hours():
    return (9, 17)


def times(open_hour, close_hour):
    return ["%02d:00" % hour for hour in range(open_hour, max(close_hour, open_hour + 1))]
