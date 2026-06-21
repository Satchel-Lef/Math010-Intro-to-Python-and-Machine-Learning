'''THE POINT OF THIS FILE: There is a program written here in Python. Without any comments (the green and the red text), it would be really hard to recognize what this is supposed to do.
But reading through the comments allows us to understand what the intention of the programmer was.'''

import random

'''This function rolls a random number on a roulette wheel and returns whether it is green, red, or black.'''
def roulette_wheel():
    number = random.randrange(0, 38)
    if 0 <= number <= 1:
        color = 0
        # green
    if 2 <= number <= 19:
        color = 1
        # black
    if 20 <= number <= 37:
        color = 2
        # red
    return color

'''This function inputs the number of rounds to play, and implements our desired strategy. It returns total winnings, total losses, and the amount of capital we need.'''
def strategy_bot(totalrounds):
    # Initializing variables.
    bet = 10
    winnings = 0
    losses = 0
    bank = 0
    necessaryfunds = 0
    spin = 1

    # Implementing strategy
    while spin <= totalrounds:
        # Spins Wheel
        color = roulette_wheel()

        # Place Bet
        bank = bank - bet

        # If lands on Black, add bet to winnings and return bet to ten dollars.
        if color == 2:
            winnings = winnings + bet
            bank = bank + (2 * bet)
            bet = 10
        # Otherwise, double the bet.
        if color == 0:
            losses = losses + bet
            bet = 2 * bet
        if color == 1:
            losses = losses + bet
            bet = 2 * bet

        # Keeps track of when we need more starting capital.
        if (bank-bet) < necessaryfunds:
            necessaryfunds = (bank-bet)

        # Increments spin counter.
        spin = spin + 1

    return winnings, losses, necessaryfunds


'''Runs the above programs and averages the earnings.'''
# initializing variables
earn = []
funds = []

for i in range(50000):
    data = strategy_bot(500)
    # creates list of the total earnings and necessary funds for each play.
    earn.append(data[0] - data[1])
    funds.append(data[2])

# prints out the average earnings and average necessary funds.
print(sum(earn) / len(earn))
print(sum(funds) / len(funds))