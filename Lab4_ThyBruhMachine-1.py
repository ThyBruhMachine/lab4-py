'''
Card Dealer
Ryan Adkins
Will ask the user how many cards to deal and then display that many random cards from a standard deck.
2/5/26
'''

import random

card_values = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
card_suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
hand = []

num_of_cards = int(input("How many cards would you like to deal? "))   

for number in range(num_of_cards):
    hand.append(random.choice(card_values) + random.choice(card_suits))

    print(hand[number])
    


