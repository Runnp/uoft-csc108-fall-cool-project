"""CSC108: Fall 2026

This code is provided solely for the personal and private use of students taking
CSC108 at the University of Toronto Mississauga. Copying for purposes other than this use is
expressly prohibited. All forms of distribution of this code, whether as given 
or with any changes, are expressly prohibited.
"""

from card import Card, SUITS, RANKS
from random import shuffle


class Deck(object):
    '''A deck of Cards.'''

    def __init__(self) -> None:
        '''A new deck with 52 face-down cards.'''

        # The top card is at self.cards[-1]
        self.cards = []
        for suit in SUITS:
            for rank in RANKS:
                self.cards.append(Card(suit, rank))

    def shuffle(self) -> None:
        '''Randomly rearrange the cards.'''

        shuffle(self.cards)

    def empty(self) -> bool:
        '''Return True iff this deck has no cards.'''

        return len(self.cards) == 0

    def get_next_card(self) -> Card:
        '''Remove and return this deck's next Card, face down.'''

        return self.cards.pop()
