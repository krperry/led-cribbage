# Research

The game that Play starts looks like Fidelity's Gin and Cribbage Challenger of
about 1982. No manual for it was found. So its look and its keys are known,
but its way to play is not. The rules here are the traditional ones.

## Sources

Read in December 2026:

- **Hardware notes:** the [MAME driver for Fidelity's card
  machines](https://github.com/mamedev/mame/blob/master/src/mame/fidelity/card.cpp),
  with the display and the names of all keys. No program code was used.
- **Rules:** Pagat on [six-card
  cribbage](https://www.pagat.com/adders/crib6.html)

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Display | eight blue-green characters of 14 lines each | MAME |
| Keys | 32: reset, clear, yes or go, knock, quit, score, no, dealer, language, conv, hand, the suits and ranks, computer and human | MAME |
| Cards | real cards with a code on the edge, which the machine read | MAME |
| Year | about 1982 | MAME |

## Guesses and choices

- Everything about how it played: what the keys did, what the window showed,
  and how well it played. Here YES/GO says go, SCORE shows the points, HAND
  reads your cards, and DEALER tells whose crib it is. KNOCK, QUIT, NO,
  LANGUAGE and CONV do nothing in cribbage.
- All sounds

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- The game deals the cards itself, because there is no card reader
- The arrow keys, and the keys that ask questions

## Which rules are used

The lower card deals first, and equal cards are cut again. The deal then
changes each time. Points are counted by the game, so nobody can miss any, and
there is no muggins. You must play if you have a card that fits. The player
who did not play the last card leads to the new count. A game ends at once
when somebody has 121 points. More than 30 points behind is a skunk, which is
told but not counted twice.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
