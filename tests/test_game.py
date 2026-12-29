"""The order of a deal, go, thirty-one, winning at once, and the app."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from cardplay import BETWEEN
from cards import card, cards
from game import DISCARD, PLAY, SHOW, Cribbage
from gamemenu import THE_ORIGINAL
from main import App
from players import OVER


def ready(mine, theirs, actor=0, dealer=1, starter="2C", **how):
    """A game in the middle of a deal, in the play."""
    game = Cribbage(humans=(0, 1), seed=1, **how)
    game.hands = [cards(mine), cards(theirs)]
    game.kept = [hand[:] for hand in game.hands]
    game.crib = cards("2D 4D 8S 10H")
    game.starter, game.dealer, game.state = card(starter), dealer, PLAY
    game.turn(actor)
    game.take_events()
    return game


def lay(game, *shorts):
    for each in shorts:
        assert game.play(card(each)), each


def test_the_deal_and_the_crib():
    game = Cribbage(humans=(0, 1), seed=4)
    assert [len(h) for h in game.hands] == [6, 6]
    assert game.actor == 1 - game.dealer
    assert not game.lay_away(game.hands[game.actor][:1])
    assert not game.lay_away(game.hands[1 - game.actor][:2])
    game.lay_away(game.hands[game.actor][:2])
    assert game.starter is None and game.actor == game.dealer
    game.lay_away(game.hands[game.actor][:2])
    assert len(game.crib) == 4 and game.starter and game.state == PLAY
    everything = [*game.hands[0], *game.hands[1], *game.crib, game.starter]
    assert len(set(everything)) == 13
    assert game.actor == 1 - game.dealer


def test_his_heels():
    for seed in range(200):
        game = Cribbage(humans=(0, 1), seed=seed)
        for _ in range(2):
            game.lay_away(game.hands[game.actor][:2])
        jack = game.starter.rank == 11
        assert game.scores[game.dealer] == 2 * jack
        if jack:
            return
    pytest.fail("no jack came")


def test_go_and_the_last_card():
    game = ready("KH QH 2H 3H", "KS QS 9S 8S")
    lay(game, "KH", "KS")                        # a pair for player 2
    assert game.scores == [0, 2]
    lay(game, "QH")                              # 30: nobody else fits
    assert game.actor == 1
    assert not game.play(card("QS"))
    assert game.go()
    assert game.scores == [1, 2] and game.count == 0
    assert game.actor == 1                       # the other one leads


def test_after_go_the_other_plays_on():
    game = ready("KH QH AH 2H", "KS QS 9S 8S")
    lay(game, "KH", "KS", "AH")
    assert not game.go()                         # a card fits: must play
    lay(game, "9S")                              # 30
    assert game.actor == 0 and game.count == 30
    game.go()
    assert game.scores[1] == 2 + 1               # the pair, and the last
    game = ready("KH 9H AH 2H", "KS QS 9S 8S")
    lay(game, "KH", "KS", "9H")                  # 29
    game.go()
    assert game.actor == 0                       # and can go on alone
    lay(game, "2H")
    assert game.scores == [2, 2] and game.count == 0 and game.actor == 1


def test_thirty_one():
    game = ready("KH AH 3H 4H", "KS QS 9S 8S")
    lay(game, "KH", "KS", "AH", "QS")
    assert game.scores == [0, 2 + 2] and game.count == 0
    assert game.actor == 0


def test_the_order_of_the_show_and_an_early_win():
    def end(scores):
        game = ready("5H 5C 5S JD", "6S 7S 8S 9H", 0, 1, "5D")
        game.scores = scores
        game.played = [(1, card("9H"))]
        game.hands = [[], []]
        game.reset(1)
        while game.moving:
            game.update(0.05)
        return game
    game = end([0, 0])
    shown = [e[1:3] for e in game.take_events() if e[0] == "shown"]
    assert shown == [("hand", 0), ("hand", 1), ("crib", 1)]
    assert game.state == BETWEEN and game.scores[0] == 29
    game = end([95, 119])                        # the other player is first
    assert game.state == OVER and game.scores == [121, 119]
    shown = [e for e in game.take_events() if e[0] == "shown"]
    assert len(shown) == 1


def test_winning_in_the_play_and_a_skunk():
    game = ready("5H 5C 5S JD", "KS 7S 8S 9H")
    game.scores = [60, 120]
    lay(game, "5H", "KS")
    assert game.state == OVER and game.scores[1] == 121
    assert ("game over", 1, True) in game.events
    assert not game.play(card("5C"))


def test_the_deal_changes():
    game = Cribbage(humans=(), seed=2, pace=0.01)
    first = game.dealer
    while game.state != BETWEEN:
        game.update(0.05)
    game.go_on()
    assert game.dealer == 1 - first


@pytest.mark.parametrize("level", (0, 1, 2))
def test_whole_games(level):
    game = Cribbage(humans=(), seed=level, level=level, pace=0.01,
                    target=61 if level else 121)
    for _ in range(9000):
        if game.state == OVER:
            break
        if game.state == BETWEEN:
            game.go_on()
        game.update(0.05)
        assert game.count <= 31 and max(game.scores) <= game.target
    assert game.state == OVER and max(game.scores) == game.target


@pytest.mark.parametrize("level", (1, 2))
def test_the_computer_does_not_look(level):
    found = set()
    for swap in range(4):
        game = ready("KH QH 2H 3H", "5S QS 9S 8S", 1, 0)
        game.level = level
        hidden = game.hands[0] + game.crib
        random.Random(swap).shuffle(hidden)
        game.hands[0], game.crib = hidden[:4], hidden[4:]
        game.kept[0] = hidden[:4]
        game.choose(1)
        found.add(game.played[0][1])
    assert len(found) == 1


# ---- in the app ----------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 4, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


def wait(app):
    for _ in range(3000):
        app.update(0.05)
        if not app.game.moving and not app.pending:
            return
    pytest.fail("still moving")


NAMES = {14: "a", 13: "k", 12: "q", 11: "j", 10: "0"}


@pytest.mark.parametrize("line", (THE_ORIGINAL, "Cribbage"))
def test_a_deal_by_ear_and_no_secrets(app, line):
    app.start_play(line, 5)
    g = app.game
    known = set()
    while g.state not in (BETWEEN, OVER):
        wait(app)
        if g.state in (DISCARD, PLAY):
            known |= {*g.kept[0], *g.hands[0], *g.gone}
            known |= {c for _, c in g.played} | (
                {g.starter} if g.starter else set())
            for key in app.now.questions():
                app.key(key)
            hidden = {c.name for c in (*g.hands[1], *g.crib)
                      if c not in known}
            told = " ".join(t for t in app.spoken[1:] if "cut the" not in t)
            assert not [n for n in hidden if n in told]
        app.draw()
        if g.state == DISCARD:
            two = g.hands[0][:2]
            known |= set(two)
            if line == THE_ORIGINAL:
                for one in two:
                    app.key(ord(NAMES.get(one.rank, str(one.rank))))
                    app.key(ord(one.suit.lower()))
                    app.key(pygame.K_RETURN)
            else:
                app.key(pygame.K_RETURN)
                assert "Mark two" in app.spoken[-1]
                app.key(pygame.K_SPACE)
                app.key(pygame.K_RIGHT)
                known |= app.now.marked | {app.now.card}
                app.key(pygame.K_SPACE)
                app.key(pygame.K_RETURN)
            assert g.state == PLAY or g.actor == 1
        elif g.state == PLAY:
            if g.playable(0):
                app.key(pygame.K_g)
                assert "must play" in app.spoken[-1]
                app.now.at = app.now.hand().index(app.now.legal()[0])
                app.key(pygame.K_RETURN)
            else:
                assert "G for go" in app.spoken[-1] or known
                app.key(pygame.K_g)
    wait(app)
    told = " ".join(app.spoken)
    assert "crib:" in told and heard(app, "peg")
    app.draw()
    app.key(pygame.K_RETURN)
    assert g.round == 2


def test_two_players_hide_their_cards(app):
    app.start_play("Cribbage, two players", 4)
    run_for(app, 2, 0.05)
    g = app.game
    for _ in range(2):
        if app.now.covered:
            app.key(pygame.K_h)
            assert "hidden" in app.spoken[-1]
            app.draw()
            app.key(pygame.K_RETURN)
        assert app.now.seat == g.actor
        for key in (pygame.K_SPACE, pygame.K_RIGHT, pygame.K_SPACE,
                    pygame.K_RETURN):
            app.key(key)
        run_for(app, 1, 0.05)
    assert g.state == PLAY and app.now.covered


def test_the_drills(app):
    app.start_play("Count the hand", 3)
    from counting import total
    while app.game.state != OVER:
        for digit in str(total(app.game.found)):
            app.key(ord(digit))
        app.key(pygame.K_RETURN)
    assert app.game.right == app.game.ROUNDS
    app.start_play("Find the best card", 3)
    while app.game.state != OVER:
        g = app.game
        best = max(g.worth, key=g.worth.get)
        app.now.at = g.hand.index(best)
        app.key(pygame.K_RETURN)
    assert app.game.right == app.game.ROUNDS


def test_show_waits_between_the_hands(app):
    app.start_play("Cribbage", 5)
    g = app.game
    g.state, g.actor = SHOW, None
    g.kept = [cards("5H 5C 5S JD"), cards("6S 7S 8S 9H")]
    g.crib, g.starter = cards("2D 4D 8C 10H"), card("5D")
    g.shows = [("hand", 0), ("hand", 1), ("crib", 1)]
    g.dealer = 1
    g.step()
    app.now.show_events()
    assert g.wait > 2.5
    app.key(pygame.K_RETURN)
    assert g.wait < 0.1
    run_for(app, 1)
    assert "29" in " ".join(app.spoken)
