from card_models import Card, Deck


def test_starting_deck():
    deck = Deck()

    # Check deck length.
    assert len(deck.cards) == 52

    # Check first and last cards.
    assert deck.cards[0].rank == "2"
    assert deck.cards[0].suit == "spades"
    assert deck.cards[-1].rank == "A"
    assert deck.cards[-1].suit == "clubs"

    # Check all cards unique.
    assert len(set(deck.cards)) == 52

def test_shuffle():
    """Note: this will sometimes fail, without a random seed."""
    deck = Deck()
    deck.shuffle()

    # Shouldn't often see same first and last cards.
    assert not all([
        deck.cards[0].rank == "2",
        deck.cards[0].suit == "spades",
        deck.cards[-1].rank == "A",
        deck.cards[-1].suit == "clubs",
    ])

def test_draw():
    """Draw a few cards from a fresh deck."""
    deck = Deck()

    card = deck.draw()
    assert card.rank == "A"
    assert card.suit == "clubs"

    card = deck.draw()
    assert card.rank == "A"
    assert card.suit == "diamonds"
