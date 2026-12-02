"""CSC108: Fall 2026

This code is provided solely for the personal and private use of students taking
CSC108 at the University of Toronto Mississauga. Copying for purposes other than this use is
expressly prohibited. All forms of distribution of this code, whether as given 
or with any changes, are expressly prohibited.
"""

from functools import total_ordering


# The four suits, representing Clubs, Diamonds, Hearts, and Spades.
SUITS = ['C', 'D', 'H', 'S']

# The 13 ranks, representing
# 2, 3, ..., 9, 10, Jack, Queen, King, and Ace.
RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', 'T', 'J', 'Q', 'K', 'A']


@total_ordering
class Card(object):
    '''A card with a rank and a suit that can be either face up or face down.
    The rank is one of deck.Deck.RANKS and the suit is one of
    deck.Deck.SUITS.'''

    def __init__(self, s: str, r: str) -> None:
        '''A new face-down Card with suit str s and rank str r.'''

        self.suit = s
        self.rank = r
        self.is_face_up = False

    def __str__(self) -> str:
        '''Return this Card's rank and suit together as a str, or 'XX' if this
        card is face down.'''

        if self.is_face_up:
            return self.rank + self.suit
        return 'XX'

    def __lt__(self, other) -> bool:
        '''Return True iff this card is less than Card other. The comparison is done
        based on the rank of the cards.'''

        #  NOTE: This function may not work correctly. You may need to fix it.
        return RANKS.index(self.rank) < RANKS.index(other.rank)

    def __eq__(self, other) -> bool:
        '''Return True iff this card is equal to Card other. The comparison is done
        based on the rank of the cards.'''

        #  NOTE: This function may not work correctly. You may need to fix it.
        return self.rank == other.rank

    def turn_over(self) -> None:
        '''Flip this card over.'''

        self.is_face_up = not self.is_face_up

    def turn_down(self) -> None:
        '''Make this card be face down.'''

        self.is_face_up = False
