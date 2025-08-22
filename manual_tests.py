"""Manual tests, focusing on printing."""

from card_models import Card, Hand, Deck


print("Fresh deck:")
deck = Deck()
deck_string = " ".join([str(card) for card in deck.cards])
print(deck_string)

print("\nTwo hands from a fresh deck:")
deck = Deck()
hands = deck.deal()

for hand in hands:
    hand.show()

print("\nTwo hands from a shuffled deck:")
deck = Deck()
deck.shuffle()
hands = deck.deal()

for hand in hands:
    hand.show()

print("\nHands, after calling .organize():")
for hand in hands:
    hand.organize()

for hand in hands:
    hand.show()
    