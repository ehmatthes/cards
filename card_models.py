"""Simulate poker hands."""

import random

import card_data


class Card:
    
    def __init__(self, rank, suit):
        # Cast to string, so integers can be used to create numerical cards.
        self.rank = str(rank)
        self.suit = suit

    def __repr__(self):
        suit_symbol = card_data.suit_names_symbols[self.suit]
        return f"{self.rank}{suit_symbol}"

    def __eq__(self, card_2):
        """Two cards are equal if their ranks match."""
        return self.rank == card_2.rank

    def __gt__(self, card_2):
        """A card is greater if its value is higher."""
        return self.value > card_2.value

    def __lt__(self, card_2):
        """A card is lesser if its value is lesser."""
        return self.value < card_2.value

    @property
    def value(self):
        """Get a numerical value for the card."""
        return card_data.ranks_values[self.rank]

def same_suit(*cards):
    """Check if all cards have the same suit.

    This handles an arbitrary number of cards, rather than comparing against
    one card.
    """
    # Support passing an arbitrary number of cards, or a single sequence of cards.
    if len(cards) == 1:
        cards = cards[0]

    suits = [c.suit for c in cards]
    return len(set(suits)) == 1


class Hand:

    def __init__(self, cards=None):
        if not cards:
            self.cards = []
        else:
            self.cards = cards

    def show(self):
        hand_string = " ".join([str(card) for card in self.cards])
        print(hand_string)

    def organize(self):
        """Put cards in a more usable order."""
        self.cards.sort(key=lambda c: (c.value, c.suit))



class Deck:
    """Bottom of the deck is the start of the list, top of the deck is the end

    This makes drawing a card efficient.
    """

    def __init__(self):
        self.cards = []
        self.reset_deck()

    def shuffle(self):
        random.shuffle(self.cards)

    def draw(self, num_cards=1):
        """Draw card/s from top of deck.

        Return a single card, or a list of cards."""
        if num_cards == 1:
            return self.cards.pop()

        return [self.cards.pop() for _ in range(num_cards)]

    def deal(self, num_hands=2, num_cards=5):
        """Return a single Hand, or list of Hand."""
        # Build empty hands, then add cards to each, one at a time.
        hands = [Hand() for _ in range(num_hands)]

        for _ in range(num_cards):
            for hand in hands:
                hand.cards.append(self.draw())

        if len(hands) == 1:
            return hands[0]

        return hands


    def reset_deck(self):
        """Build a standard, unshuffled deck."""
        ranks = card_data.ranks_values.keys()
        suits = card_data.suit_names_symbols.keys()

        for rank in ranks:
            for suit in suits:
                card = Card(rank, suit)
                self.cards.append(card)
