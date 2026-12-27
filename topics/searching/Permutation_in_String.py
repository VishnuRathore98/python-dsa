def check_inclusion(s1, s2):
    if len(s1) > len(s2):
        return False

    need = [0] * 26
    window = [0] * 26
    for ch in s1:
        need[ord(ch) - ord('a')] += 1

    k = len(s1)
    for i in range(len(s2)):
        window[ord(s2[i]) - ord('a')] += 1          # add new right char

        if i >= k:
            window[ord(s2[i - k]) - ord('a')] -= 1  # remove char leaving the window

        if window == need:
            return True

    return False


print(check_inclusion("ab", "eidbaooo"))   # True -> "ba"
print(check_inclusion("ab", "eidboaoo"))   # False