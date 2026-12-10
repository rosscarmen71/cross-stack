def book(slot, taken=()):
    return "taken" if slot in taken else "yours"
