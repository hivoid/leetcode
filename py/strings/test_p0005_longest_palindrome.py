import pytest
from strings.p0005_longest_palindrome import longest_palindrome


@pytest.mark.parametrize(
    "s, expected",
    [
        # 边界
        ("", ""),
        ("a", "a"),
        ("ac", "a"),
        ("abcd", "a"),
        # 奇数长度
        ("babad", "bab"),
        ("abacdfgdcaba", "aba"),
        ("abcba", "abcba"),
        ("abaab", "baab"),
        # 偶数长度
        ("cbbd", "bb"),
        ("abba", "abba"),
        ("aacabdkacaa", "aca"),
        # 连续相同字符
        ("aa", "aa"),
        ("aaa", "aaa"),
        ("aaaa", "aaaa"),
        ("aabaa", "aabaa"),
        ("abaaba", "abaaba"),
        ("aaabb", "aaa"),
        ("aabbaa", "aabbaa"),
        # 极端
        ("a" * 1000, "a" * 1000),
        ("ab" * 5, "ababababa"),
    ],
)
def test_longest_palindrome(s, expected):
    assert longest_palindrome(s) == expected
