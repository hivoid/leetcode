package arrays

import (
	"math"
	"testing"
)

// ---------- 表驱动测试：覆盖全部手工用例 ----------

func TestFindMedianSortedArrays(t *testing.T) {
	tests := []struct {
		name  string
		nums1 []int
		nums2 []int
		want  float64
	}{
		// 边界：空数组
		{"both empty -> NaN", nil, nil, math.NaN()},
		{"nums1 empty, odd total", nil, []int{1, 2, 3}, 2},
		{"nums1 empty, even total", nil, []int{1, 2}, 1.5},
		{"nums2 empty", []int{1, 2, 3}, nil, 2},
		{"single vs empty", []int{2}, nil, 2},

		// 最小规模
		{"single vs single", []int{1}, []int{2}, 1.5},
		{"single vs single reversed", []int{2}, []int{1}, 1.5},

		// 历史回归用例：曾经出过 bug 的输入
		{"short all in left (i==len1)", []int{1}, []int{2, 3, 4, 5}, 3},
		{"nums2 entirely smaller (j==len2)", []int{3, 4}, []int{1, 2}, 2.5},
		{"missed shrink condition", []int{5, 100}, []int{1, 2, 3, 4}, 3.5},
		{"integer division case", []int{10}, []int{1, 2, 3, 4, 5}, 3.5},
		{"large gap", []int{100}, []int{1, 2, 3, 4, 5}, 3.5},

		// 常规用例
		{"leetcode example 1", []int{1, 3}, []int{2}, 2},
		{"leetcode example 2", []int{1, 2}, []int{3, 4}, 2.5},
		{"interleaved", []int{1, 3, 5, 7}, []int{2, 4, 6, 8, 9}, 5},
		{"interleaved 2", []int{1, 3}, []int{2, 7}, 2.5},
		{"same values", []int{1, 2}, []int{1, 2}, 1.5},

		// 重复元素
		{"all duplicates", []int{2, 2, 2}, []int{1, 1, 1}, 1.5},
		{"all zeros", []int{0, 0}, []int{0, 0}, 0},

		// 负数
		{"negative numbers", []int{-5, -3}, []int{-2, -1}, -2.5},
		{"mixed signs", []int{-10, 0, 10}, []int{-5, 5}, 0},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got := FindMedianSortedArrays(tt.nums1, tt.nums2)
			if math.IsNaN(tt.want) {
				if !math.IsNaN(got) {
					t.Fatalf("FindMedianSortedArrays(%v, %v) = %v, want NaN", tt.nums1, tt.nums2, got)
				}
				return
			}
			if diff := math.Abs(got - tt.want); diff > 1e-9 {
				t.Fatalf("FindMedianSortedArrays(%v, %v) = %v, want %v (diff %v)",
					tt.nums1, tt.nums2, got, tt.want, diff)
			}
		})
	}
}
