import random
import string

import pytest
from p0003_length_of_longest_substring import (  # type: ignore[no-redef]
    length_of_longest_substring,
    length_of_longest_substring_optimized,
)


@pytest.mark.parametrize(
    "s, expected",
    [
        ("", 0),  # 空字符串
        ("a", 1),  # 单字符
        ("abcabcbb", 3),  # 经典用例："abc"
        ("bbbbb", 1),  # 全部重复
        ("pwwkew", 3),  # 经典用例："wke"
        ("dvdf", 3),  # 需要跳过重复字符："vdf"
        ("abba", 2),  # 左边界回退测试
        ("tmmzuxt", 5),  # "mzuxt"
        ("anviaj", 5),  # "nviaj"
        (" ", 1),  # 空格字符
        ("a b c a", 3),  # 包含空格
        ("你好你好", 2),  # Unicode 字符
        ("🙂🙃🙂", 2),  # Emoji
        ("aA1!a", 4),  # 大小写和符号
    ],
)
def test_length_of_longest_substring(s: str, expected: int) -> None:
    assert length_of_longest_substring(s) == expected
    assert length_of_longest_substring_optimized(s) == expected


def brute_force(s: str) -> int:
    """暴力解法，用于小规模随机测试的对照。"""
    best = 0
    for i in range(len(s)):
        seen = set()
        for j in range(i, len(s)):
            if s[j] in seen:
                break
            seen.add(s[j])
            best = max(best, j - i + 1)
    return best


@pytest.mark.parametrize(
    "s",
    [
        "abcabcbb",
        "bbbbb",
        "pwwkew",
        "dvdf",
        "abba",
        "tmmzuxt",
        "anviaj",
        "a b c a",
        "你好你好",
        "🙂🙃🙂",
        "aA1!a",
    ],
)
def test_against_brute_force(s: str) -> None:
    assert length_of_longest_substring(s) == brute_force(s)
    assert length_of_longest_substring_optimized(s) == brute_force(s)


def test_random_against_brute_force() -> None:
    rng = random.Random(42)
    alphabet = "abcde"

    for _ in range(200):
        s = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 20)))
        assert length_of_longest_substring(s) == brute_force(s), f"failed for {s!r}"
        assert length_of_longest_substring_optimized(s) == brute_force(s), (
            f"failed for {s!r}"
        )


def test_long_all_unique() -> None:
    s = string.ascii_letters + string.digits  # 62 个互不重复字符
    assert length_of_longest_substring(s) == len(s)
    assert length_of_longest_substring_optimized(s) == len(s)


def test_long_all_same() -> None:
    s = "a" * 1000
    assert length_of_longest_substring(s) == 1
    assert length_of_longest_substring_optimized(s) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-q"])
