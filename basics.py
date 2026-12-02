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