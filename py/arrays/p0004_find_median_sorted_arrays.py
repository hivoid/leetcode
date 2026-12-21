def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    # 确保 nums1 为元素较少的列表
    # 1. 遍历完较小的元素即可确定中位数位置
    # 2. 较大的元素也不会下标超限
    #    (例外：两列表元素相同且i=0时，nums2[half-i]=nums2[len2]，此时 j=len2 位置表示nums2 整体在左边)
    # 3. nums1 也有一个下标超限的情况: i = len1, 此位置表示
    len1 = len(nums1)
    len2 = len(nums2)
    if len1 > len2:
        nums1, nums2 = nums2, nums1
        len1, len2 = len2, len1

    # hi 取 len1, 二分查找 i 的范围为 0 到 hi(即len1)
    # i 和 j 表示的是nums1 和 nums2 的右半元素最左侧下标
    # i-1 和 j-1 表示的是 nums1 和 nums2 的左半元素最右侧下标
    # 即 (i,j) 及其以右部分为整体右半部分
    # 即 (i-1,j-1) 及其以左部分为整体左半部分
    # i 为 0 时 nums1 全部在右, i 为 len1 时 nums1 全部在左
    lo, hi = 0, len1
    # half 为左半部分元素数量(偶数为 total/2, 奇数 total/2+1)
    # 两者统一计算如下
    half = (len1 + len2 + 1) // 2
    # 因为中位数判断逻辑在循环里, 故需要 i 能遍历完所有元素
    # 故需要用 <= 表示 lo == hi 时也不会漏掉 return
    while lo <= hi:
        # 历史算法用 (hi + lo + 1) // 2 时 i 永远不会命中下标 0
        # 不再使用 (hi + lo + 1) // 2 目的为确保 i 能遍历所有
        i = (hi + lo) // 2
        j = half - i
        if i > 0 and j < len2 and nums1[i - 1] > nums2[j]:
            hi = i - 1
        elif j > 0 and i < len1 and nums2[j - 1] > nums1[i]:
            lo = i + 1
        else:
            # i == 0 时表示 nums1 全部在右半部分
            nums1LeftMax = nums1[i - 1] if i > 0 else float("-inf")
            # i == len1 时表示 nums1 全部在左半部分
            nums1RightMin = nums1[i] if i < len1 else float("inf")
            nums2LeftMax = nums2[j - 1] if j > 0 else float("-inf")
            nums2RightMin = nums2[j] if j < len2 else float("inf")
            if (len1 + len2) % 2 == 1:
                return max(nums1LeftMax, nums2LeftMax)
            return (
                max(nums1LeftMax, nums2LeftMax) + min(nums1RightMin, nums2RightMin)
            ) / 2
