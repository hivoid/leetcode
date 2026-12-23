import math
import random

import pytest
from arrays.p0004_find_median_sorted_arrays import find_median_sorted_arrays

# ---------- 表驱动测试：覆盖全部手工用例 ----------

CASES = [
    # (说明, nums1, nums2, 期望值)
    # 边界：空数组
    ("both empty -> nan", [], [], math.nan),
    ("nums1 empty, odd total", [], [1, 2, 3], 2),
    ("nums1 empty, even total", [], [1, 2], 1.5),
    ("nums2 empty", [1, 2, 3], [], 2),
    ("single vs empty", [2], [], 2),
    # 最小规模
    ("single vs single", [1], [2], 1.5),
    ("single vs single reversed", [2], [1], 1.5),
    # 历史回归用例：曾经出过 bug 的输入
    ("short all in left (i == len1)", [1], [2, 3, 4, 5], 3),
    ("nums2 entirely smaller (j == len2)", [3, 4], [1, 2], 2.5),
    ("missed shrink condition", [5, 100], [1, 2, 3, 4], 3.5),
    ("integer division case", [10], [1, 2, 3, 4, 5], 3.5),
    ("large gap", [100], [1, 2, 3, 4, 5], 3.5),
    # 常规用例
    ("leetcode example 1", [1, 3], [2], 2),
    ("leetcode example 2", [1, 2], [3, 4], 2.5),
    ("interleaved", [1, 3, 5, 7], [2, 4, 6, 8, 9], 5),
    ("interleaved 2", [1, 3], [2, 7], 2.5),
    ("same values", [1, 2], [1, 2], 1.5),
    # 重复元素
    ("all duplicates", [2, 2, 2], [1, 1, 1], 1.5),
    ("all zeros", [0, 0], [0, 0], 0),
    # 负数
    ("negative numbers", [-5, -3], [-2, -1], -2.5),
    ("mixed signs", [-10, 0, 10], [-5, 5], 0),
]


@pytest.mark.parametrize(
    "nums1, nums2, want",
    [pytest.param(c[1], c[2], c[3], id=c[0]) for c in CASES],
)
def test_find_median_sorted_arrays(nums1, nums2, want):
    got = find_median_sorted_arrays(nums1, nums2)
    if math.isnan(want):
        assert math.isnan(got), f"{nums1}, {nums2}: got {got}, want nan"
    else:
        assert got == pytest.approx(want, abs=1e-9), (
            f"{nums1}, {nums2}: got {got}, want {want}"
        )


# ---------- 参考实现与对拍 ----------


def reference_median(a: list[int], b: list[int]) -> float:
    """用排序实现中位数，作为对拍基准（只用于测试）。"""
    merged = sorted(a + b)
    if not merged:
        return math.nan
    n = len(merged)
    if n % 2:
        return float(merged[n // 2])
    return (merged[n // 2 - 1] + merged[n // 2]) / 2


def test_random_against_reference():
    """随机性质测试：大量随机输入与参考实现对拍。"""
    rng = random.Random(42)  # 固定种子，保证可复现

    for it in range(10000):
        m = rng.randint(0, 30)  # 长度 0~30，覆盖空数组
        n = rng.randint(0, 30)
        nums1 = sorted(rng.randint(-10, 10) for _ in range(m))  # 小值域制造重复
        nums2 = sorted(rng.randint(-10, 10) for _ in range(n))

        want = reference_median(nums1, nums2)
        got = find_median_sorted_arrays(nums1, nums2)

        if math.isnan(want):
            assert math.isnan(got), f"iter {it}: {nums1}, {nums2}: got {got}"
        else:
            assert got == pytest.approx(want, abs=1e-9), (
                f"iter {it}: {nums1}, {nums2}: got {got}, want {want}"
            )


def test_large_input():
    """大规模输入：验证正确性（同时可作为性能冒烟测试）。"""
    size = 1 << 20  # 各 100 万元素
    rng = random.Random(1)
    nums1 = sorted(rng.randrange(10**9) for _ in range(size))
    nums2 = sorted(rng.randrange(10**9) for _ in range(size))

    got = find_median_sorted_arrays(nums1, nums2)
    want = reference_median(nums1, nums2)
    assert got == pytest.approx(want, abs=1e-9)
