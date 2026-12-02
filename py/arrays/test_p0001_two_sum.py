import pytest
from arrays.p0001_two_sum import two_sum


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 3], 6, [0, 1]),
        ([-3, 4, 3, 90], 0, [0, 2]),
        ([1, 2], 10, []),
    ],
)
def test_two_sum(nums, target, expected):
    assert two_sum(nums, target) == expected


# def test_two_sum():
#     assert two_sum([2, 7, 11, 15], 9) == [0, 1]
#     assert two_sum([3, 2, 4], 6) == [1, 2]
