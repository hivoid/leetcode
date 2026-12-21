package arrays

import "math"

func FindMedianSortedArrays(nums1 []int, nums2 []int) float64 {
	len1, len2 := len(nums1), len(nums2)
	if len1 > len2 {
		len1, len2 = len2, len1
		nums1, nums2 = nums2, nums1
	}
	lo, hi := 0, len1
	half := (len1 + len2 + 1) / 2
	for lo <= hi {
		i := (lo + hi) / 2
		j := half - i
		if i > 0 && j < len2 && nums1[i-1] > nums2[j] {
			hi = i - 1
		} else if j > 0 && i < len1 && nums2[j-1] > nums1[i] {
			lo = i + 1
		} else {
			nums1LeftMax, nums1RightMin := math.Inf(-1), math.Inf(1)
			nums2LeftMax, nums2RightMin := math.Inf(-1), math.Inf(1)
			if i > 0 {
				nums1LeftMax = float64(nums1[i-1])
			}
			if i < len1 {
				nums1RightMin = float64(nums1[i])
			}
			if j > 0 {
				nums2LeftMax = float64(nums2[j-1])
			}
			if j < len2 {
				nums2RightMin = float64(nums2[j])
			}
			if (len1+len2)%2 == 1 {
				return math.Max(nums1LeftMax, nums2LeftMax)
			} else {
				return float64(math.Max(nums1LeftMax, nums2LeftMax)+math.Min(nums1RightMin, nums2RightMin)) / 2
			}
		}
	}
	panic("unreachable")
}
