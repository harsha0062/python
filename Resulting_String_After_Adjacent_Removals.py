def resultingString(s):
    # Stack stores characters as numbers 0-25 (a=0, ..., z=25)
    stack = []

    for c in s:
        # Convert the current character to its alphabet index
        ci = ord(c) - ord('a')

        # Push the character if the stack is empty or it is not adjacent
        # to the top character in the alphabet (cyclic, so 'a' and 'z' are adjacent)
        if not stack or ((ci + 1) % 26 != stack[-1] and (ci - 1) % 26 != stack[-1]):
            stack.append(ci)
        else:
            # Adjacent characters cancel each other out
            stack.pop()

    # Convert the remaining indices back to characters and join them
    return "".join(chr(ci + ord('a')) for ci in stack)


# Input inside the code
s = "abcd"

print(resultingString(s))