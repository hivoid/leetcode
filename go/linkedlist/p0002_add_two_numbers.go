package linkedlist

type ListNode struct {
	Val  int
	Next *ListNode
}

// addAndSplit 假设 a、b 在 0-9，carry 在 0-1。
func addAndSplit(a, b, carry int) (nextCarry, digit int) {
	sum := a + b + carry
	return sum / 10, sum % 10
}

func AddTwoNumbers(l1 *ListNode, l2 *ListNode) *ListNode {
	dummy := &ListNode{}
	cur := dummy
	carry := 0
	for l1 != nil || l2 != nil || carry != 0 {
		cur.Next = &ListNode{}
		var v1, v2 int
		if l1 != nil {
			v1 = l1.Val
			l1 = l1.Next
		}
		if l2 != nil {
			v2 = l2.Val
			l2 = l2.Next
		}
		carry, cur.Next.Val = addAndSplit(v1, v2, carry)
		cur = cur.Next
	}

	return dummy.Next
}
