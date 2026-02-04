"""
Nathan Brooks
2/4/2026
Card Chooser
Allows user to select how many cards they wish to draw, and gives them 
cards based on their selection
"""
import random

#Setting up all the lists needed
cardValues = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
cardSuits = ["c", "h", "s", "d"]

#Value is a dummy string to help later
drawnCards = ["value"]

# User input
cardNumber = int(input("How many cards would you like to draw? "))


# Loop for the cards
for number in range(cardNumber):
    # This is a dummy string to get inside the loop
    card = "value"
    while card in drawnCards:
        
        # The random values of the card is determined
        valueNum = random.randint(0,12)
        suitNum = random.randint(0,3)
        
        # The cards are corrected. Ie: a value of 0 = A or 12 = K
        value = cardValues[valueNum]
        suit = cardSuits[suitNum]

        # The card is made
        card = value + suit
    
    # Card is added to list
    drawnCards.append(card)

# Removing Dummy value
drawnCards.remove("value")

print(drawnCards)
print(cardNumber)