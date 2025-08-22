Cards
===

A model of playing cards, mostly for teaching purposes.

The current implementation is meant to illustrate a number of programming concepts. This is not meant as the best or most performant way to model playing cards.

Running demo
---

Clone or download this project, and run the demo:

```sh
$ python manual_tests.py
Fresh deck:
2♠ 2♥ 2♦ 2♣ 3♠ 3♥ ... K♠ K♥ K♦ K♣ A♠ A♥ A♦ A♣

Two hands from a fresh deck:
A♣ A♥ K♣ K♥ Q♣
A♦ A♠ K♦ K♠ Q♦

Two hands from a shuffled deck:
8♦ 6♦ 10♥ 5♥ K♠
8♠ A♦ Q♥ Q♦ 6♣

Hands, after calling .organize():
5♥ 6♦ 8♦ 10♥ K♠
6♣ 8♠ Q♦ Q♥ A♦
```

Running tests
---

Tests require pytest.

```sh
$ uv pip install pytest
$ pytest
platform darwin -- Python 3.13.5, pytest-8.4.1, pluggy-1.6.0
rootdir: /Users/.../cards
configfile: pyproject.toml
collected 10 items                                                                                                                  

test_cards.py ..........                                                                                                                                        [100%]

==================== 10 passed in 0.02s ====================
```
