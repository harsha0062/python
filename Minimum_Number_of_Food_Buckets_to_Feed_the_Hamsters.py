def minimumBuckets(hamsters):
    # If there is no empty spot, no bucket can be placed
    if not any(c == '.' for c in hamsters):
        return -1

    # If there are no hamsters, no buckets are needed
    if not any(c == 'H' for c in hamsters):
        return 0

    # Two adjacent hamsters at the start or end cannot both be fed
    if hamsters[:2] == 'HH' or hamsters[-2:] == 'HH':
        return -1

    # Three hamsters in a row means the middle one has no free neighbor
    if 'HHH' in hamsters:
        return -1

    n = len(hamsters)

    # Convert to a list so characters can be modified
    hamsters = list(hamsters)

    # Count of buckets placed
    res = 0

    # Look for the pattern H.H and place one bucket in the middle,
    # which feeds both hamsters
    for i in range(1, n - 1):
        prev, curr, next = hamsters[i - 1], hamsters[i], hamsters[i + 1]

        if curr == '.' and prev == 'H' and next == 'H':
            res += 1
            # Mark both hamsters as handled
            hamsters[i - 1] = '.'
            hamsters[i + 1] = '.'

    # Each remaining hamster needs its own bucket
    for i in range(n):
        if hamsters[i] == 'H':
            res += 1

    return res


# Input inside the code
hamsters = "H..H.H"

print(minimumBuckets(hamsters))