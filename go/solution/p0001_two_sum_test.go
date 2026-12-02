package solution

import "testing"

func TestTwoSum(t *testing.T) {
	cases := []struct {
		name   string
		nums   []int
		target int
		want   []int
	}{
		{"basic", []int{2, 7, 11, 15}, 9, []int{0, 1}},
		{"duplicate", []int{3, 3}, 6, []int{0, 1}},
		{"negative", []int{-3, 4, 3, 90}, 0, []int{0, 2}},
	}
	for _, c := range cases {
		t.Run(c.name, func(t *testing.T) {
			got := TwoSum(c.nums, c.target)
			if len(got) != 2 || got[0] != c.want[0] || got[1] != c.want[1] {
				t.Fatalf("TwoSum(%v, %d) = %v, want %v", c.nums, c.target, got, c.want)
			}
		})
	}
}
