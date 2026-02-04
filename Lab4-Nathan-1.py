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
drawnCards = []

# User input
cardNumber = int(input("How many cards would you like to draw? "))

print(cardNumber)


# Main Loop for determining randomness
for number in range(cardNumber):
    # Makes the random numbers
    valueNum = random.randint(0,12)
    suitNum = random.randint(0,3)
 
    #Makes the random numbers into the proper values. (IE 12 = K)
    value = cardValues[valueNum]
    suit = cardSuits[suitNum]
    
    #Puts the new cards into a list
    card = value + suit
    while card in drawnCards:
        valueNum = random.randint(0,12)
        suitNum = random.randint(0,3)
        
        value = cardValues[valueNum]
        suit = cardSuits[suitNum]

        card = value + suit
    drawnCards.append(card)
        
print(cardNumber)
print(drawnCards)