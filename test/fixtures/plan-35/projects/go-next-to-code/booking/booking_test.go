package booking

import "testing"

func TestOneSlotPerOpeningHour(t *testing.T) {
	if got := Slots(9, 12); len(got) != 3 {
		t.Fatalf("Slots(9, 12) = %v", got)
	}
}
