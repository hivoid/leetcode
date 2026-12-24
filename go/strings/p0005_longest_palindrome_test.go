package strings

import (
	"math/rand"
	"strings"
	"testing"
)

// ---------- 辅助函数 ----------

func isPalindrome(s string) bool {
	for i, j := 0, len(s)-1; i < j; i, j = i+1, j-1 {
		if s[i] != s[j] {
			return false
		}
	}
	return true
}

// 暴力解法：枚举所有子串，返回最长回文的长度，作为对照基准
func bruteForceLen(s string) int {
	best := 0
	for i := 0; i < len(s); i++ {
		for j := i + 1; j <= len(s); j++ {
			if isPalindrome(s[i:j]) && j-i > best {
				best = j - i
			}
		}
	}
	return best
}

// ---------- 表驱动测试 ----------

func TestLongestPalindrome(t *testing.T) {
	tests := []struct {
		name string
		in   string
		want string
	}{
		// 边界情况
		{"空串", "", ""},
		{"单字符", "a", "a"},
		{"两个相同字符", "aa", "aa"},
		{"全相同字符", "aaaa", "aaaa"},

		// 无有效回文
		{"无长度>1的回文", "abcda", "a"},

		// 经典 LeetCode 5 用例
		{"奇数长度回文", "babad", "bab"},
		{"偶数长度回文", "cbbd", "bb"},
		{"复杂用例", "aacabdkacaa", "aca"},

		// 回文位置
		{"整串就是回文", "abcba", "abcba"},
		{"回文在开头", "abb", "bb"},
		{"回文在中间", "xabay", "aba"},

		// 结构性用例
		{"周期串abab", "abababab", "abababa"},
		{"回文触发整串提前终止", "abcddcba", "abcddcba"},

		// 特殊字符（同时验证哨兵/边界安全性）
		{"含^字符", "a^a^", "a^a"},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got := LongestPalindrome(tt.in)
			if got != tt.want {
				t.Errorf("LongestPalindrome(%q) = %q, want %q", tt.in, got, tt.want)
			}
		})
	}
}

// ---------- 随机对照测试 ----------

func TestLongestPalindromeRandom(t *testing.T) {
	r := rand.New(rand.NewSource(42)) // 固定种子，失败可复现

	for iter := 0; iter < 2000; iter++ {
		// 用小字母表，更容易随机出回文结构
		n := r.Intn(12)
		b := make([]byte, n)
		for i := range b {
			b[i] = byte('a' + r.Intn(3))
		}
		s := string(b)

		got := LongestPalindrome(s)

		// 性质 1：结果本身必须是回文
		if !isPalindrome(got) {
			t.Fatalf("输入 %q 返回 %q，不是回文", s, got)
		}
		// 性质 2：结果长度必须等于暴力解法算出的最长回文长度
		if want := bruteForceLen(s); len(got) != want {
			t.Fatalf("输入 %q 返回 %q（长度 %d），最长回文长度应为 %d", s, got, len(got), want)
		}
		// 性质 3：结果必须是原串的子串
		if !strings.Contains(s, got) {
			t.Fatalf("输入 %q 返回 %q，不是原串的子串", s, got)
		}
	}
}

// ---------- 长输入性能测试（可选）----------

func BenchmarkLongestPalindrome(b *testing.B) {
	for _, n := range []int{100, 1000, 10000} {
		// 最坏情况：全相同字符
		s := strings.Repeat("a", n)
		b.Run("worst_n="+string(rune('0'+n%10)), func(b *testing.B) {
			for i := 0; i < b.N; i++ {
				LongestPalindrome(s)
			}
		})
	}
}
