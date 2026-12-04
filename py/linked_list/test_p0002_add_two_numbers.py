from __future__ import annotations

import random

import pytest

# 兼容两种运行方式：linked_list 是否为包
try:  # linked_list 有 __init__.py 时，pytest 以包模块导入
    from .p0002_add_two_numbers import (
        ListNode,
        add_two_numbers,
        add_two_numbers_optimized,
    )
except ImportError:  # 在 linked_list/ 内直接运行，或被当作顶层模块导入
    from p0002_add_two_numbers import (  # type: ignore[no-redef]
        ListNode,
        add_two_numbers,
        add_two_numbers_optimized,
    )


IMPLS = [add_two_numbers, add_two_numbers_optimized]
IMPL_IDS = ["original", "optimized"]


# ============================================================
# 辅助函数
# ============================================================


def build_list(nums: list[int] | None) -> ListNode | None:
    """逆序数位列表 → 链表。如 [2,4,3] 表示 342。"""
    if nums is None:
        return None
    dummy = ListNode()
    cur = dummy
    for x in nums:
        cur.next = ListNode(x)
        cur = cur.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int] | None:
    """链表 → 逆序数位列表；None → None。"""
    if head is None:
        return None
    out: list[int] = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


def int_to_list(n: int) -> list[int]:
    """非负整数 → 逆序数位列表；0 → [0]。"""
    if n == 0:
        return [0]
    digits: list[int] = []
    while n:
        digits.append(n % 10)
        n //= 10
    return digits


def list_to_int(nums: list[int]) -> int:
    """逆序数位列表 → 非负整数；[0] → 0。"""
    value = 0
    for d in reversed(nums):
        value = value * 10 + d
    return value


def node_count(head: ListNode | None) -> int:
    n = 0
    while head is not None:
        n += 1
        head = head.next
    return n


# ============================================================
# 用例表： (l1, l2, expected)
# ============================================================

CASES: list[tuple[list[int] | None, list[int] | None, list[int] | None]] = [
    # ---- LeetCode 经典 ----
    ([2, 4, 3], [5, 6, 4], [7, 0, 8]),  # 342 + 465 = 807
    ([0], [0], [0]),  # 0 + 0
    ([5], [5], [0, 1]),  # 5 + 5 = 10，末位进位
    ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9], [8, 9, 9, 9, 0, 0, 0, 1]),  # 9999999 + 9999
    # ---- 不等长 ----
    ([1], [9, 9, 9], [0, 0, 0, 1]),  # 1 + 999 = 1000
    ([1, 8], [0], [1, 8]),  # 81 + 0，无进位
    (
        [9],
        [1, 9, 9, 9, 9, 9, 9, 9, 9, 9],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    ),  # 9 + 999999999
    ([1, 2, 3], [4], [5, 2, 3]),  # 321 + 4 = 325
    # ---- 含 0 ----
    ([0], [1, 2, 3], [1, 2, 3]),
    ([0], [0, 0, 1], [0, 0, 1]),  # 0 + 100
    ([0, 1], [0, 2], [0, 3]),  # 10 + 20 = 30
    # ---- None（原题约束外，防御性覆盖） ----
    (None, None, None),
    (None, [1, 2, 3], [1, 2, 3]),
    ([4, 5], None, [4, 5]),
]


# ============================================================
# 1. 正确性：每个实现对照固定期望
# ============================================================


@pytest.mark.parametrize("impl", IMPLS, ids=IMPL_IDS)
@pytest.mark.parametrize("a, b, expected", CASES)
def test_correctness(impl, a, b, expected):
    assert to_list(impl(build_list(a), build_list(b))) == expected


# ============================================================
# 2. 两实现互相等价（优化不改变语义）
# ============================================================


@pytest.mark.parametrize("a, b, _", CASES)
def test_implementations_agree(a, b, _):
    r1 = to_list(add_two_numbers(build_list(a), build_list(b)))
    r2 = to_list(add_two_numbers_optimized(build_list(a), build_list(b)))
    assert r1 == r2


# ============================================================
# 3. 不修改输入链表
# ============================================================


@pytest.mark.parametrize("impl", IMPLS, ids=IMPL_IDS)
@pytest.mark.parametrize("a, b, _", CASES)
def test_inputs_not_mutated(impl, a, b, _):
    l1, l2 = build_list(a), build_list(b)
    before1, before2 = to_list(l1), to_list(l2)
    impl(l1, l2)
    assert to_list(l1) == before1
    assert to_list(l2) == before2


# ============================================================
# 4. 随机大数：与 Python 原生大整数对拍
# ============================================================


@pytest.mark.parametrize("impl", IMPLS, ids=IMPL_IDS)
def test_random_big_numbers(impl):
    rng = random.Random(20241204)  # 固定种子，可复现
    for _ in range(200):
        n1 = rng.randrange(10 ** rng.randint(1, 60))
        n2 = rng.randrange(10 ** rng.randint(1, 60))
        result = to_list(impl(build_list(int_to_list(n1)), build_list(int_to_list(n2))))
        assert list_to_int(result) == n1 + n2


# ============================================================
# 5. 边界：None、单节点、连续进位链
# ============================================================


@pytest.mark.parametrize("impl", IMPLS, ids=IMPL_IDS)
def test_both_none(impl):
    assert impl(None, None) is None


@pytest.mark.parametrize("impl", IMPLS, ids=IMPL_IDS)
def test_single_carry_chain(impl):
    # 99 + 1 = 100，进位链跨两个节点
    assert to_list(impl(build_list([9, 9]), build_list([1]))) == [0, 0, 1]


# ============================================================
# 6. 结果长度：优化版在不等长场景下结果仍完整
# ============================================================


def test_long_uneven_length_result():
    long_nums = [9] * 1000  # 1000 个 9
    short_nums = [1]
    r1 = add_two_numbers(build_list(long_nums), build_list(short_nums))
    r2 = add_two_numbers_optimized(build_list(long_nums), build_list(short_nums))
    assert to_list(r1) == to_list(r2)
    assert node_count(r2) == 1001  # 结果应有 1001 位


# ============================================================
# 7. 显式锁定优化版的「共享尾节点」语义
# ============================================================


def test_optimized_shares_tail_when_no_carry():
    l1 = build_list([1, 2, 3])
    l2 = build_list([4])
    result = add_two_numbers_optimized(l1, l2)  # 321 + 4 = 325 → [5,2,3]

    assert result is not l1
    assert result is not None and result.next is l1.next  # 共享节点对象


def test_original_never_shares_tail():
    l1 = build_list([1, 2, 3])
    l2 = build_list([4])
    result = add_two_numbers(l1, l2)

    assert result is not None and result.next is not l1.next


# ============================================================
# 8. 随机小规模「结构不变」性质：输出节点 val 均在 0~9
# ============================================================


@pytest.mark.parametrize("impl", IMPLS, ids=IMPL_IDS)
def test_digits_are_valid(impl):
    rng = random.Random(7)
    for _ in range(100):
        a = [rng.randint(0, 9) for _ in range(rng.randint(1, 20))]
        b = [rng.randint(0, 9) for _ in range(rng.randint(1, 20))]
        head = impl(build_list(a), build_list(b))
        while head is not None:
            assert 0 <= head.val <= 9
            head = head.next
