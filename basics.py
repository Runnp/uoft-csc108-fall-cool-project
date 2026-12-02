"""2. Create a program basics.py that imports card and deck. In the main body of the program program, do the following:
• Create a Card with suit “H” and rank “5”.
• Create another Card with suit “D” and rank “8”.
• Print the two cards, using plain old print.
• Use < to compare the two cards and print a message if the first one is smaller.
"""

from card import Card
from deck import Deck

if __name__ == "__main__":
    card1 = Card("H", "5")
    card2 = Card("D", "8")

    print(card1)
    print(card2)

    if card1 < card2:
        print("The first card is smaller.")

    deck = Deck()
    deck.shuffle()

    cards = []

    for i in range(5):
        card = deck.get_next_card()
        card.turn_over()
        cards.append(card)

    for card in cards:
        print(card)