package arrays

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
			if (len1+len2)%2 == 1 {
				if i == 0 {
					return float64(nums2[j-1])
				}
				if j == 0 {
					return float64(nums1[i-1])
				}
				return float64(max(nums1[i-1], nums2[j-1]))
			} else {
				if i == 0 {
					if j == len2 {
						return float64((nums2[j-1] + nums1[0])) / 2
					}
					if len1 == 0 {
						return float64(nums2[j-1]+nums2[j]) / 2
					}
					return float64((nums2[j-1] + min(nums1[0], nums2[j]))) / 2
				}
				if j == 0 {
					return float64((nums1[i-1] + nums2[0])) / 2
				}
				if i == len1 {
					return float64((max(nums1[i-1], nums2[j-1]) + nums2[j])) / 2
				}
				return float64((max(nums1[i-1], nums2[j-1]) + min(nums1[i], nums2[j]))) / 2
			}
		}
	}
	panic("unreachable")
}
