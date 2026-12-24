package strings

func LongestPalindrome(s string) string {
	maxLen, palLeft := 0, 0
	strLen := len(s)

	for i := 0; i < strLen; i++ {
		curLen := 1
		left, right := i-1, i+1

		for left >= 0 && s[i] == s[left] {
			left--
			curLen++
		}
		for right < strLen && s[i] == s[right] {
			right++
			curLen++
		}
		for left >= 0 && right < strLen && s[left] == s[right] {
			left--
			right++
			curLen += 2
		}
		if curLen > maxLen {
			palLeft = left + 1
			maxLen = curLen
		}
	}

	return s[palLeft : palLeft+maxLen]
}
