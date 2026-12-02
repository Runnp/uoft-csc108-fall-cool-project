"""CSC108: Fall 2026

This code is provided solely for the personal and private use of students taking
CSC108 at the University of Toronto Mississauga. Copying for purposes other than this use is
expressly prohibited. All forms of distribution of this code, whether as given 
or with any changes, are expressly prohibited.
"""

from card import Card
from deck import Deck
from player import Player
from scorecard import Scorecard

from typing import Tuple, List, Union
Card_or_None = Union[Card, None]


def deal(deck: Deck) -> Tuple[List[Card], List[Card]]:
    '''Deal deck it into two piles of equal size, each a list of cards. Return a
    tuple containing the two piles. Precondition: deck contains an even number
    of cards.'''

    pile1 = []
    pile2 = []
    while not deck.empty():
        # Since deck size is even, we can deal pairs of cards.
        pile1.append(deck.get_next_card())
        pile2.append(deck.get_next_card())

    return pile1, pile2

def get_ready(player1: Player, player2: Player,
              pot: List[Card_or_None]) -> Tuple[Card_or_None, Card_or_None]:
    '''Prepare for a hand by taking one card from each player, face up. Return
    those two cards as a tuple and add them to the top of the pot. If one of the
    players runs out of cards during this process, None(s) will appear.'''

    card1 = player1.play_card()
    card2 = player2.play_card()
    if card1 is not None:
        card1.turn_over()
    if card2 is not None:
        card2.turn_over()
    pot.extend([card1, card2])

    return card1, card2

def print_hand_result(card1: Card, comparison: str, card2: Card, player1: Player, player2: Player) -> None:
    '''Print the result of a hand; card1 and card2 are the cards played,
    comparison is either '>' or '<' as appropriate, and player1 and player2 are
    the two Players.'''

    print('{} {} {}; Score = {} to {}'\
          .format(card1, comparison, card2, player1.total_cards(), player2.total_cards()))

def deal_to_pot(num_cards: int, player1: Player, player2: Player, pot: List[Card_or_None]) -> None:
    '''Get num_cards extra face-down cards from each player (the cards could
    be None), and add them to the pot.'''

    for i in range(num_cards):
        card1 = player1.play_card()
        card2 = player2.play_card()
        pot.extend([card1, card2])

def play_hand(card1: Card, card2: Card, pot: List[Card_or_None],
              player1: Player, player2: Player) -> Tuple[Card, Card, List[Card_or_None]]:
    '''Process one hand of War.  card1 and card2 are the cards that were
    played by player1 and player2 and pot is the list of cards that are at stake
    in this hand, to be won by whichever player played the higher card. If card1
    and card2 are equal, deal three more face-down cards from each player to the
    pot.'''

    if card1 > card2:
        print_hand_result(card1, '>', card2, player1, player2)
        player1.win_hand(pot)

    elif card2 > card1:

        # Indent a bit so we can differentiate player2 wins as they fly by in
        # the output.
        print("     "),
        print_hand_result(card1, '<', card2, player1, player2)
        player2.win_hand(pot)

    else:
        # It's a tie.
        print("War!")

        deal_to_pot(2, player1, player2, pot)

    # If we just initiated a war, the pot has cards in it.  Otherwise,
    # we just completed a hand and the pot is empty.
    card1, card2 = get_ready(player1, player2, pot)

    # card1 could be None, as could card2, but if so, the calling loop will
    # terminate.
    return card1, card2, pot

def play(scorecard: Scorecard) -> None:
    '''Play a round of the game War.'''

    # Create and shuffle a new deck, then deal it into two even piles.
    deck = Deck()
    deck.shuffle()
    pile1, pile2 = deal(deck)

    # Create the two players, each with one of the piles dealt.
    player1 = Player(pile1)
    player2 = Player(pile2)

    num_hands = 0

    # The pot of cards available to be won in this hand.
    pot = []
    card1, card2 = get_ready(player1, player2, pot)

    # As long as both players have cards left, keep playing hands of the game.
    # But if we hit 5000 hands, stop the game.
    while num_hands < 5000 and card1 is not None and card2 is not None:
        card1, card2, pot = play_hand(card1, card2, pot, player1, player2)
        num_hands += 1

    # Declare the winner.
    if player1 > player2:
        print("Player 1 wins the game!")
    else:
        print("Player 2 wins the game!")

    scorecard.record_game_results(num_hands)


if __name__ == "__main__":
    scorecard = Scorecard()

    for i in range(100):
        play(scorecard)

    print(scorecard)
