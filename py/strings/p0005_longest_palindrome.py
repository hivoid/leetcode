def longest_palindrome(s: str) -> str:
    strLen = len(s)
    palLeft, maxLen = 0, 0

    for i in range(strLen):
        left, right = i - 1, i + 1
        curLen = 1
        while left >= 0 and s[left] == s[i]:
            left -= 1
            curLen += 1
        while right < strLen and s[right] == s[i]:
            right += 1
            curLen += 1
        while left >= 0 and right < strLen and s[left] == s[right]:
            left -= 1
            right += 1
            curLen += 2
        if curLen > maxLen:
            maxLen = curLen
            palLeft = left + 1
    return s[palLeft : palLeft + maxLen]
