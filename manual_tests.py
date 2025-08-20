"""Manual tests, focusing on printing."""

from card_models import Card, Hand, Deck

# Fresh deck.
deck = Deck()
deck_string = " ".join([str(card) for card in deck.cards])
print(deck_string)

# # Hands from fresh deck.
# deck = Deck()
# hands = deck.deal()

# for hand in hands:
#     hand.show()


# print("---")

# # Hands from shuffled deck.
# deck = Deck()
# deck.shuffle()
# hands = deck.deal()

# for hand in hands:
#     hand.show()
