"""What hands, cribs and cards in play are worth."""
import pytest
from helpers import make_app                                   # noqa: F401

from cards import card, cards
from counting import count_hand, count_play, count_words, total


@pytest.mark.parametrize("hand, starter, worth", (
    ("5H 5C 5S JD", "5D", 29),                   # the best hand there is
    ("5H 5C 5S 5D", "10D", 28),
    ("2H 4C 6S 8D", "10C", 0),
    ("2H 4C 6S 8D", "KC", 0),
    ("7H 8C 8S 9D", "6D", 16),
    ("3H 3C 4S 5D", "5C", 20),                   # four runs of three
    ("3H 3C 3S 4D", "5C", 21),
    ("AH 2C 3S 4D", "5H", 7),
    ("QH KC AS 2D", "9H", 0),                    # no way around
    ("10H JH QH KH", "5C", 4 + 4 + 8),
    ("JD 2C 4S 6H", "8D", 1),
    ("AH 4H 6H 8H", "10H", 5 + 4),
    ("6H 6C 9S 9D", "3D", 8 + 2 + 4),
    ("AH AC 2S 3D", "3C", 16)))
def test_hands(hand, starter, worth):
    assert total(count_hand(cards(hand), card(starter))) == worth


def test_a_flush_in_the_hand_and_in_the_crib():
    hand = cards("2H 4H 6H 8H")
    for starter, mine, crib in (("10C", 4, 0), ("10H", 5, 5)):
        assert total(count_hand(hand, card(starter))) == mine
        assert total(count_hand(hand, card(starter), crib=True)) == crib
    hand = cards("2H 4H 6H 8C")                  # the starter cannot help
    assert total(count_hand(hand, card("10H"))) == 0


def test_the_jack_that_is_the_starter_is_no_nobs():
    assert total(count_hand(cards("2C 4S 6H 8D"), card("JD"))) == 0


@pytest.mark.parametrize("played, worth", (
    ("5H", 0), ("5H KD", 2), ("KH QD AS KC", 2), ("7H 7D", 2),
    ("7H 7D 7C", 6), ("4H 4D 4C 4S", 12), ("3H 5D 4C", 3),
    ("4H 5D 6C", 5), ("5H 3D 4C 2S 6D", 5), ("5H 3D 3C 4S", 2),
    ("2H 3D 9C 4S", 0), ("AH 3D 2C", 3), ("QH KD AC", 0),
    ("10H 10D AC 10C", 2), ("8H 7D 7C 6S", 0),   # a pair is between
    ("KH 8H 7D 7C", 2)))
def test_the_play(played, worth):
    assert total(count_play(cards(played))) == worth


def test_words():
    found = count_hand(cards("5H 5C 4S 6D"), card("JD"))
    words = count_words(found)
    assert "a run from 4 to 6" in words and "a pair of fives" in words
    assert words.endswith(str(total(found)))
