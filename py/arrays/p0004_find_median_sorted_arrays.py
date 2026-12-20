def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    len1 = len(nums1)
    len2 = len(nums2)
    if len1 > len2:
        nums1, nums2 = nums2, nums1
        len1, len2 = len2, len1
    lo, hi = 0, len1
    half = (len1 + len2 + 1) // 2
    while lo <= hi:
        i = (hi + lo) // 2
        j = half - i
        nums1LeftMax = nums1[i - 1] if i > 0 else float("-inf")
        nums1RightMin = nums1[i] if i < len1 else float("inf")
        nums2LeftMax = nums2[j - 1] if j > 0 else float("-inf")
        nums2RightMin = nums2[j] if j < len2 else float("inf")
        if nums1LeftMax <= nums2RightMin and nums2LeftMax <= nums1RightMin:
            if (len1 + len2) % 2 == 1:
                return max(nums1LeftMax, nums2LeftMax)
            return (
                max(nums1LeftMax, nums2LeftMax) + min(nums1RightMin, nums2RightMin)
            ) / 2
        elif nums1LeftMax > nums2RightMin:
            hi = i - 1
        else:
            lo = i + 1
