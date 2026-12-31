# LED Cribbage

Six-card cribbage for two, for blind and sighted players. You can play it
entirely by ear. The original game looks like Fidelity's Gin and Cribbage
Challenger of about 1982, with real cards beside the machine. Both kinds of
player play the same game by the same rules.

The extended games have a table with a peg board, a short game, two players at
one keyboard, and drills for counting.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-cribbage/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This is made like the Gin and Cribbage Challenger, a machine of about 1982. It
plays the other hand and keeps the score. Real cards lay beside it.

Type a card as on the machine: its number or J, Q, K or A, 0 for the ten, then
its suit, C, D, H or S, then Enter. Or go through your cards with the arrow
keys and press Enter.

First choose two cards for the crib, one after the other. Then play your cards
in turn. If no card fits, press G for go. Delete clears what you typed.

W reads your cards, O the count, I the starter and whose crib it is, T the
score, and L what you can do.

The first player with 121 points wins at once, even in the middle of the play.
The lower card deals first, and then you take turns.

Both get six cards and lay two away, face down. These four are the crib. It
belongs to the dealer. Then a starter card is turned up. If it is a jack, the
dealer gets 2 for his heels.

In the play you lay down cards in turn and count aloud. Pictures are 10, an
ace is 1. The count may not go over 31. If you have no card that fits, say go.
The last card before the count starts again brings 1, or 2 if it makes exactly
31.

Also in the play, a count of 15 brings 2. A second card of the same rank
brings 2, a third 6, a fourth 12. The last cards on the table that make a run
of three or more, in any order, bring one for each.

Then the hands are counted, each with the starter: first the other player's,
then the dealer's, then the crib. Each way to make 15 brings 2, a pair 2,
three alike 6, four alike 12, and a run one for each card. Four cards of one
suit in the hand bring 4, or 5 with the starter. In the crib only all five
count. The jack of the starter's suit is his nobs, for 1.

If the loser is more than 30 points behind, it is a skunk.

| Key | What it does |
|---|---|
| 2 to 9, 0, J Q K A, then C D H S, Enter | Choose a card |
| Arrow keys, Enter | Go through your cards, and choose one |
| G | Go |
| Delete | Clear what you typed |
| W | Your cards |
| O | The count |
| I | The starter, and whose crib it is |
| T | Score |
| L | What you can do now |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Computer players:** easy; regular; hard. At first regular. How well it
  lays cards away and plays.
- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it plays.
- **Counting aloud:** each point; totals only. At first each point. Each point
  says why, or you hear only the totals.

### The extended games

- **Cribbage:** at a table with a peg board
- **Short game to 61:** once around the board
- **Cribbage, two players:** for two people at one keyboard. The cards are
  hidden until the next player presses Enter.

Options:

- **Computer players:** easy; regular; hard. At first regular. How well it
  lays cards away and plays.
- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it plays.
- **Points to win:** 121; 61. At first 121. For the game at the table.
- **Counting aloud:** each point; totals only. At first each point. Each point
  says why, or you hear only the totals.
- **Practice:** Count the hand; Find the best card.

## How to play the extended games

### Cribbage at a table

The first player with 121 points wins at once, even in the middle of the play.
The lower card deals first, and then you take turns.

Both get six cards and lay two away, face down. These four are the crib. It
belongs to the dealer. Then a starter card is turned up. If it is a jack, the
dealer gets 2 for his heels.

To lay cards away, go to each of the two with the arrow keys, mark it with
Space, and press Enter.

In the play you lay down cards in turn and count aloud. Pictures are 10, an
ace is 1. The count may not go over 31. If you have no card that fits, say go.
The last card before the count starts again brings 1, or 2 if it makes exactly
31.

Also in the play, a count of 15 brings 2. A second card of the same rank
brings 2, a third 6, a fourth 12. The last cards on the table that make a run
of three or more, in any order, bring one for each.

Then the hands are counted, each with the starter: first the other player's,
then the dealer's, then the crib. Each way to make 15 brings 2, a pair 2,
three alike 6, four alike 12, and a run one for each card. Four cards of one
suit in the hand bring 4, or 5 with the starter. In the crib only all five
count. The jack of the starter's suit is his nobs, for 1.

If the loser is more than 30 points behind, it is a skunk.

| Key | What it does |
|---|---|
| Left and Right Arrow | Go through your cards |
| Space | Mark a card for the crib, or play it |
| Enter | Lay the marked cards away, play this card, go on |
| G | Say go |
| C | The count, and the cards that made it |
| H | Your cards |
| T | The starter and whose crib it is |
| S | Score |
| L | What you can do now |

### Count the hand

You hear a hand of four cards and the starter. Type how many points it is
worth and press Enter. Then you hear each part of the count. If it is a crib,
a flush needs all five cards.

| Key | What it does |
|---|---|
| 0 to 9 | Type the points |
| Enter | Answer |
| Delete | Clear |
| C | The cards again |

### Find the best card

Some cards are on the table, and you hear the count. Go through your four
cards with the arrow keys and press Enter on the one that brings the most
points now. If two bring the same, both are right.

| Key | What it does |
|---|---|
| Left and Right Arrow | Go through your cards |
| Enter | Play this card |
| C | The table |
| H | Your cards |

## Practice

Practice is in Options, when Game type is extended.

- **Count the hand:** eight hands: how many points?
- **Find the best card:** eight times: which card brings the most points now?

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original cribbage

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go through your cards, and choose one. |
| A | Choose a card. |
| B | Go. |
| X | Your cards. |
| Y | The count. |
| Left bumper | The starter, and whose crib it is. |
| Right bumper | What you can do now. |
| Right trigger | Score. |
| Right stick, left and right | Choose a character. Press the stick to type it. Choose a card. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Clear what you typed. |

### Cribbage at a table

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go through your cards. |
| A | Lay the marked cards away, play this card, go on. |
| B | Say go. |
| X | Mark a card for the crib, or play it. |
| Y | The count, and the cards that made it. |
| Left bumper | Your cards. |
| Right bumper | The starter and whose crib it is. |
| Left trigger | What you can do now. |
| Right trigger | Score. |

### Count the hand

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Choose a character to type. A types it. Type the points. |
| A | Type the character that you chose. If you chose none: Answer. |
| Right trigger | Answer. |
| B | Clear. |
| X | The cards again. |

### Find the best card

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go through your cards. |
| A | Play this card. |
| X | The table. |
| Y | Your cards. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Cribbage`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDCribbageSetup-<version>.exe` with Inno Setup 6. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `counting.py`: what a hand, a crib and a card in play are worth
- `game.py`: the order of a deal, go, winning, and the computer's play
- `handheld.py`: keys, words and picture of the original
- `tables.py`: keys, words and sounds at the table, and the drills
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `cards.py`: cards: the deck, their names and how they look
- `cardplay.py`: a hand to walk through, shared by the card games
- `fidelity.py`: the look of the old card machines
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Cribbage is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Fidelity, and contains no
part of its programs, manuals, recordings or artwork.
