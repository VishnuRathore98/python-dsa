def character_replacement(s, k):
    counts = {}
    left = 0
    max_freq = 0       # highest count of any single letter seen in a window
    best = 0

    for right in range(len(s)):
        counts[s[right]] = counts.get(s[right], 0) + 1
        max_freq = max(max_freq, counts[s[right]])

        # too many replacements needed -> shrink window
        if (right - left + 1) - max_freq > k:
            counts[s[left]] -= 1
            left += 1

        best = max(best, right - left + 1)

    return best


print(character_replacement("ABAB", 2))      # 4
print(character_replacement("AABABBA", 1))   # 4