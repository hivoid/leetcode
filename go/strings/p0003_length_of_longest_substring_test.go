package strings

import (
	"math/rand"
	"strings"
	"testing"
)

func TestLengthOfLongestSubstring(t *testing.T) {
	cases := []struct {
		s        string
		expected int
	}{
		{"", 0},
		{"a", 1},
		{"abcabcbb", 3},
		{"bbbbb", 1},
		{"pwwkew", 3},
		{"dvdf", 3},
		{"abba", 2},
		{"tmmzuxt", 5},
		{"anviaj", 5},
		{" ", 1},
		{"a b c a", 3}, // 3 个空格，最长 "a b" 或 " b c"
		{"a bcda", 5},
		{"aA1!a", 4},
	}
	for _, c := range cases {
		if got := LengthOfLongestSubstring(c.s); got != c.expected {
			t.Errorf("LengthOfLongestSubstring(%q) = %d, want %d", c.s, got, c.expected)
		}
	}
}

func bruteForce(s string) int {
	best := 0
	for i := 0; i < len(s); i++ {
		seen := make(map[byte]bool)
		for j := i; j < len(s); j++ {
			if seen[s[j]] {
				break
			}
			seen[s[j]] = true
			if l := j - i + 1; l > best {
				best = l
			}
		}
	}
	return best
}

func TestAgainstBruteForce(t *testing.T) {
	rng := rand.New(rand.NewSource(42))
	alphabet := "abcde"
	for i := 0; i < 500; i++ {
		n := rng.Intn(21)
		var sb strings.Builder
		for j := 0; j < n; j++ {
			sb.WriteByte(alphabet[rng.Intn(len(alphabet))])
		}
		s := sb.String()
		if got, want := LengthOfLongestSubstring(s), bruteForce(s); got != want {
			t.Fatalf("LengthOfLongestSubstring(%q) = %d, want %d", s, got, want)
		}
	}
}

func TestLongInputs(t *testing.T) {
	if got := LengthOfLongestSubstring(strings.Repeat("a", 1000)); got != 1 {
		t.Errorf("all same: got %d, want 1", got)
	}
	unique := "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
	if got := LengthOfLongestSubstring(unique); got != len(unique) {
		t.Errorf("all unique: got %d, want %d", got, len(unique))
	}
}
