def firstMatchingIndex(s):
    # Get the length of the string
    n = len(s)

    # Start checking from the first index
    i = 0

    # Compare characters from the start and the corresponding
    # character from the end
    while i < n:
        if s[i] == s[n - i - 1]:
            # Return the first index where the characters match
            return i

        i += 1

    # Return -1 if no matching index is found
    return -1


# Input inside the code
s = "abca"

print(firstMatchingIndex(s))