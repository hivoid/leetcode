package strings

func LengthOfLongestSubstring(s string) int {
	left, maxLength := 0, 0
	lastPos := make(map[rune]int)
	for idx, char := range []rune(s) {
		if pos, ok := lastPos[char]; ok && pos >= left {
			left = pos + 1
		}
		lastPos[char] = idx
		maxLength = max(maxLength, idx-left+1)
	}
	return maxLength
}
