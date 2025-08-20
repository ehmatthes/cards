from card_models import Card, Deck


def test_starting_deck():
    deck = Deck()

    # 52 cards?
    assert len(deck.cards) == 52

    # Expected first and last card?
    two_spades = Card(rank="2", suit="spades")
    ace_clubs = Card(rank="A", suit="clubs")

    assert deck.cards[0] == two_spades
    assert deck.cards[-1] == ace_clubs

    # All cards unique?
    while deck.cards:
        card = deck.cards.pop()
        assert card not in deck.cards

def test_shuffle():
    """Note: this will sometimes fail, without a random seed."""
    deck = Deck()
    deck.shuffle()

    # Expected first and last card not first, last.
    two_spades = Card(rank="2", suit="\u2660")
    ace_clubs = Card(rank="A", suit="\u2663")

    # Make sure they're not both still in starting position.
    two_spades_first = two_spades == deck.cards[0]
    ace_clubs_last = ace_clubs == deck.cards[-1]
    assert not (two_spades_first and ace_clubs_last)

def test_draw():
    """Make two decks. Draw cards from first deck, should match second."""
    deck_a = Deck()
    deck_b = Deck()

    for index in range(51, 0, -1):
        card_a = deck_a.draw()
        card_b = deck_b.cards[index]
        print(card_a, card_b)

        assert card_a == card_b