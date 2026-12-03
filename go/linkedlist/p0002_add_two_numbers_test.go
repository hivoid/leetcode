package linkedlist

import (
	"reflect"
	"testing"
)

// buildList 用切片构建链表，便于构造测试输入。
func buildList(vals []int) *ListNode {
	dummy := &ListNode{}
	cur := dummy
	for _, v := range vals {
		cur.Next = &ListNode{Val: v}
		cur = cur.Next
	}
	return dummy.Next
}

// listToSlice 把链表转成切片，便于比较。
func listToSlice(head *ListNode) []int {
	var out []int
	for head != nil {
		out = append(out, head.Val)
		head = head.Next
	}
	return out
}

func TestAddTwoNumbers(t *testing.T) {
	tests := []struct {
		name string
		l1   []int
		l2   []int
		want []int
	}{
		{
			name: "基本用例",
			l1:   []int{2, 4, 3},
			l2:   []int{5, 6, 4},
			want: []int{7, 0, 8},
		},
		{
			name: "零加零",
			l1:   []int{0},
			l2:   []int{0},
			want: []int{0},
		},
		{
			name: "单节点无进位",
			l1:   []int{1},
			l2:   []int{2},
			want: []int{3},
		},
		{
			name: "单节点产生进位",
			l1:   []int{5},
			l2:   []int{5},
			want: []int{0, 1},
		},
		{
			name: "连续进位",
			l1:   []int{9, 9, 9, 9, 9, 9, 9},
			l2:   []int{9, 9, 9, 9},
			want: []int{8, 9, 9, 9, 0, 0, 0, 1},
		},
		{
			name: "长度不同",
			l1:   []int{1},
			l2:   []int{9, 9},
			want: []int{0, 0, 1},
		},
		{
			name: "一方为零",
			l1:   []int{1, 8},
			l2:   []int{0},
			want: []int{1, 8},
		},
		{
			name: "高位补零不影响",
			l1:   []int{0, 1},
			l2:   []int{0, 0, 1},
			want: []int{0, 1, 1},
		},
		{
			name: "空输入都为空",
			l1:   nil,
			l2:   nil,
			want: nil,
		},
		{
			name: "空输入一方为空",
			l1:   []int{1, 2, 3},
			l2:   nil,
			want: []int{1, 2, 3},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got := AddTwoNumbers(buildList(tt.l1), buildList(tt.l2))
			gotSlice := listToSlice(got)
			if !reflect.DeepEqual(gotSlice, tt.want) {
				t.Fatalf("AddTwoNumbers(%v, %v) = %v, want %v",
					tt.l1, tt.l2, gotSlice, tt.want)
			}
		})
	}
}

// TestAddTwoNumbersNoTailZero 专门断言结果不会多出尾随 0 节点。
func TestAddTwoNumbersNoTailZero(t *testing.T) {
	got := AddTwoNumbers(buildList([]int{1}), buildList([]int{2}))
	if got == nil {
		t.Fatal("got nil, want [3]")
	}
	if got.Next != nil {
		t.Fatalf("结果末尾多出节点，got %v, want [3]", listToSlice(got))
	}
	if got.Val != 3 {
		t.Fatalf("got %d, want 3", got.Val)
	}
}

// TestAddTwoNumbersDoesNotMutateInput 验证输入链表本身未被修改。
func TestAddTwoNumbersDoesNotMutateInput(t *testing.T) {
	l1 := buildList([]int{2, 4, 3})
	l2 := buildList([]int{5, 6, 4})

	AddTwoNumbers(l1, l2)

	if got := listToSlice(l1); !reflect.DeepEqual(got, []int{2, 4, 3}) {
		t.Fatalf("l1 被修改，got %v", got)
	}
	if got := listToSlice(l2); !reflect.DeepEqual(got, []int{5, 6, 4}) {
		t.Fatalf("l2 被修改，got %v", got)
	}
}
