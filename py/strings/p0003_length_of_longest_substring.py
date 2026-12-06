def length_of_longest_substring(s: str) -> int:
    max_length = 0
    wd = []
    for char in s:
        if char in wd:
            del wd[: wd.index(char) + 1]
        wd.append(char)
        max_length = max(max_length, len(wd))
    return max_length


def length_of_longest_substring_optimized(s: str) -> int:
    max_length = 0
    last_pos = {}
    left = 0
    for idx, char in enumerate(s):
        if char in last_pos and last_pos[char] >= left:
            left = last_pos[char] + 1
        last_pos[char] = idx
        max_length = max(max_length, idx - left + 1)
    return max_length
