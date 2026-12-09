package booking_checks

import (
	"testing"

	"example.com/booking/booking"
)

func TestNoSlotsWhenClosed(t *testing.T) {
	if got := booking.Slots(9, 9); len(got) != 0 {
		t.Fatalf("Slots(9, 9) = %v", got)
	}
}
