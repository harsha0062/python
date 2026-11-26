def canAliceWin(n: int) -> bool:
    # Alice starts by taking 10 stones
    stones_to_take = 10

    # 'a' represents Alice's turn, 'b' represents Bob's turn
    turn = 'a'

    # Keep taking stones while the required amount is available
    while stones_to_take <= n:
        # Switch turns after each move
        if turn == 'a':
            turn = 'b'
        else:
            turn = 'a'

        # Remove the stones taken in this move
        n -= stones_to_take

        # The next player must take one fewer stone
        stones_to_take -= 1

    # Alice wins if the game ends on Bob's turn
    return turn == 'b'


# Input inside the code
n = 12

print(canAliceWin(n))