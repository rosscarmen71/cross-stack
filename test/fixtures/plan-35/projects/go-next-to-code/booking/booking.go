package booking

// Slots lists one slot per opening hour, from open up to close.
func Slots(open, close int) []int {
	out := []int{}
	for hour := open; hour < close; hour++ {
		out = append(out, hour)
	}
	return out
}
