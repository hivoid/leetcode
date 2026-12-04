from __future__ import annotations

__all__ = ["ListNode", "add_two_numbers", "add_two_numbers_optimized"]


class ListNode:
    __slots__ = ("next", "val")

    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:  # 便于调试与断言失败时阅读
        return f"ListNode({self.val})"


def add_two_numbers(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    dummy = ListNode()
    cur = dummy
    carry = 0
    while l1 is not None or l2 is not None or carry != 0:
        if l1 is None:
            v1 = 0
        else:
            v1 = l1.val
            l1 = l1.next

        if l2 is None:
            v2 = 0
        else:
            v2 = l2.val
            l2 = l2.next
        total = v1 + v2 + carry
        carry = total // 10
        cur.next = ListNode(total % 10)
        cur = cur.next

    return dummy.next


def add_two_numbers_optimized(
    l1: ListNode | None, l2: ListNode | None
) -> ListNode | None:
    """优化版：主循环去分支 + 剩余部分无进位时直接拼接。

    注意：carry 为 0 时直接复用剩余节点，输出会与输入共享尾节点。
    """
    node_cls = ListNode
    dummy = node_cls()
    cur = dummy
    carry = 0

    while l1 is not None and l2 is not None:
        total = l1.val + l2.val + carry
        carry = total // 10
        cur.next = node_cls(total % 10)
        cur = cur.next
        l1 = l1.next
        l2 = l2.next

    rest = l1 if l1 is not None else l2
    if carry == 0:
        cur.next = rest
        return dummy.next

    while rest is not None:
        total = rest.val + carry
        carry = total // 10
        cur.next = node_cls(total % 10)
        cur = cur.next
        rest = rest.next

    if carry:
        cur.next = node_cls(carry)

    return dummy.next
