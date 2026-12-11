def canMakeSubsequence(s, t):
    # Lengths of the two strings
    n, m = len(s), len(t)

    # a tracks the matched prefix of s with no skip allowed
    # b tracks the matched prefix of s when one character may be skipped
    a, b = 0, 0

    # Go through each character of t
    for c in t:
        # Advance b if the current character of t matches s[b]
        if s[b] == c and b < n:
            b += 1

        # b can always be at least one step beyond a (using the one skip)
        b = max(b, min(a + 1, n))

        # Advance a if the current character of t matches s[a]
        if s[a] == c and a < n:
            a += 1

        # If b has covered all of s, the condition is satisfied
        if b == n:
            return True

    # Not enough characters of s were covered
    return False


# Input inside the code
s = "abc"
t = "abd"

print(canMakeSubsequence(s, t))