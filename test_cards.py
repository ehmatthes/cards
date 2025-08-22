from card_models import Card, Deck
import card_models as cm


# --- Card tests ---

def test_comparisons():
    """Test equality, gt, and lt comparisons."""
    ace_diamonds = Card(rank="A", suit="diamonds")
    ace_spades = Card(rank="A", suit="spades")
    seven_clubs = Card(rank="7", suit="clubs")

    # Equality
    assert ace_diamonds == ace_spades
    assert ace_diamonds != seven_clubs

    # GT
    assert ace_diamonds > seven_clubs
    assert not seven_clubs > ace_diamonds

    # LT
    assert seven_clubs < ace_diamonds
    assert not ace_diamonds < seven_clubs

def test_same_suit_comparison():
    """Test same_suit() method."""
    # two cards, three cards, list of cards.
    ace_diamonds = Card(rank="A", suit="diamonds")
    two_diamonds = Card(rank="2", suit="diamonds")
    three_diamonds = Card(rank="3", suit="diamonds")
    four_clubs = Card(rank="7", suit="clubs")

    # Check with individual cards.
    assert cm.same_suit(ace_diamonds, two_diamonds)
    assert cm.same_suit(ace_diamonds, two_diamonds, three_diamonds)
    assert not cm.same_suit(ace_diamonds, four_clubs)

    # Check with sequence of cards.
    assert cm.same_suit([ace_diamonds, two_diamonds, three_diamonds])
    assert not cm.same_suit([ace_diamonds, two_diamonds, four_clubs])


# --- Deck tests ---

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
    # Can't use set without defining __hash__(), which I don't want to do.
    # Keep it simple, and not sure what mixing decks would look like.
    ranks_suits = [c.rank + c.suit for c in deck.cards]
    assert len(set(ranks_suits)) == 52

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

def test_draw_multiple():
    """Draw multiple cards at once."""
    deck = Deck()
    cards = deck.draw(5)

    assert len(cards) == 5
    assert len(deck.cards) == 47

