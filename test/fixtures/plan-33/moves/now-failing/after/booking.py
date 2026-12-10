"""A tiny room booking app: the product of the sample moves."""
ROOMS = {"small": 60, "large": 100}


def price(room, nights):
    return ROOMS[room] * nights


def book(bookings, room, night):
    if (room, night) in bookings:
        raise ValueError("already booked")
    bookings.add((room, night))
    return bookings


def cancel(bookings, room, night):
    bookings.discard((room, night))
    return bookings


def discount(total):
    return total * 0.8 if total >= 300 else total
