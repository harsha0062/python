def longestSubarray(nums):
    # Length of the array
    n = len(nums)

    # p[i] = length of the non-decreasing run ending at index i
    p = [1] * n

    # s[i] = length of the non-decreasing run starting at index i
    s = [1] * n

    # Build the prefix run lengths from left to right
    for i in range(1, n):
        if nums[i - 1] <= nums[i]:
            p[i] = p[i - 1] + 1

    # Build the suffix run lengths from right to left
    for i in range(n - 2, -1, -1):
        if nums[i] <= nums[i + 1]:
            s[i] = s[i + 1] + 1

    # A single element is always a valid answer
    res = 1

    for i in range(n):
        # Remove nums[i] and extend the run ending just before it
        if i > 0:
            res = max(res, p[i - 1] + 1)

        # Remove nums[i] and extend the run starting just after it
        if i < n - 1:
            res = max(res, s[i + 1] + 1)

        # Remove nums[i] and join the left run with the right run
        # if the neighbors are in non-decreasing order
        if i > 0 and i < n - 1 and nums[i - 1] <= nums[i + 1]:
            res = max(res, p[i - 1] + 1 + s[i + 1])

    # Return the longest length found
    return res


# Input inside the code
nums = [1, 2, 5, 3, 4]

print(longestSubarray(nums))