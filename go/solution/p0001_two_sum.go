package solution

// TwoSum 返回 nums 中和为 target 的两个元素的下标。
// 时间复杂度 O(n)，空间复杂度 O(n)。
func TwoSum(nums []int, target int) []int {
	lookup := make(map[int]int, len(nums))
	for i, v := range nums {
		if j, ok := lookup[target-v]; ok {
			return []int{j, i}
		}
		lookup[v] = i
	}
	return nil
}
