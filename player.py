"""CSC108: Fall 2026

This code is provided solely for the personal and private use of students taking
CSC108 at the University of Toronto Mississauga. Copying for purposes other than this use is
expressly prohibited. All forms of distribution of this code, whether as given 
or with any changes, are expressly prohibited.
"""

from card import Card

from typing import List, Union
from functools import total_ordering


@total_ordering
class Player(object):

    def __init__(self, cards: List[Card]) -> None:
        '''A new player with a list of face-down Cards that have been dealt to
        him or her, and no cards in his or her winnings pile. The top card in
        both cards and winnings is at position -1.'''

        self.dealt = cards
        self.winnings = []

    def __str__(self) -> str:
        '''Return a string that shows the number of cards in this players
        dealt pile and winnings pile.'''

        return "Dealt = {}; Won = {}".format(len(self.dealt), len(self.winnings))

    def __lt__(self, other) -> bool:
        '''Return True iff this player is losing to the other player (i.e., has
        fewer total cards than other).'''

        return self.total_cards() < other.total_cards()

    def __eq__(self, other) -> bool:
        '''Return True iff this player is tied with the other player (i.e., has
        the same number of cards as other).'''

        return self.total_cards() == other.total_cards()

    def total_cards(self) -> int:
        '''Return the total number of cards that this player has in his/her
        dealt pile and winnings pile combined.'''

        return len(self.dealt) + len(self.winnings)

    def win_hand(self, cards_won: List[Card]) -> None:
        '''This player has won a hand. Add cards_won (a list of Cards, which
        may be a mixture of face-up and face-down) to the top of his/her
        winnings pile and make cards_won empty.'''

        self.winnings.extend(cards_won)
        cards_won.clear()

    def play_card(self) -> Union[Card, None]:
        '''Remove and return the top card, face down, from this Player's dealt
        pile. If that leaves the pile empty, turn all the cards in the winnings
        pile face down and make the winnings pile be the new dealt pile. If the
        player has no cards at all, return None.'''

        if len(self.dealt) == 0:
            for card in self.winnings:
                card.turn_down()

            self.dealt = self.winnings
            self.winnings = []

        if len(self.dealt) == 0:
            return None

        card = self.dealt.pop()

        if len(self.dealt) == 0:
            for won_card in self.winnings:
                won_card.turn_down()

            self.dealt = self.winnings
            self.winnings = []

        return card
