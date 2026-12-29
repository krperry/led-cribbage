"""Draws LED Cribbage: the machine, a lit table and the peg board."""
import pygame

from device import CYAN
from fidelity import CardMachine
from panel import BLACK, OFF, RED, WHITE, YELLOW


class Board(CardMachine):
    CASE, TRIM = (30, 48, 40), (130, 200, 150)

    def board(self, surface, names, scores, before, target) -> None:
        """Two tracks of holes. The front peg is where the score is."""
        for seat in (0, 1):
            y = 150 + seat * 26
            self.text(surface, names[seat], (100, y), 18)
            gap = 900 / target
            for hole in range(1, target + 1):
                x = 180 + hole * gap
                on = hole in (scores[seat], before[seat])
                if on:
                    self.light(surface, (round(x), y), "dot" if seat == 0
                               else "diamond", RED if seat == 0 else CYAN, 9)
                else:
                    pygame.draw.circle(surface, (90, 90, 90) if hole % 5 == 0
                                       else OFF, (x, y), 2)
            self.text(surface, str(scores[seat]), (1115, y), 22, YELLOW)

    def table(self, surface, theirs, crib, dealer, starter, played, count,
              me, mine, at, marked) -> None:
        self.row(surface, (330, 206, 540, 90), theirs, wide=62, high=90)
        self.row(surface, (70, 340, 230, 100), crib, wide=68, high=100)
        self.text(surface, f"{dealer}: CRIB", (185, 460), 18)
        for i, (seat, one) in enumerate(played):
            gap = min(74, 560 // max(1, len(played)))
            self.card(surface, (330 + i * gap, 322 if seat != me else 356,
                                70, 100), one)
        self.text(surface, f"COUNT {count}", (600, 484), 24, YELLOW)
        if starter:
            self.card(surface, (980, 340, 70, 100), starter)
        self.text(surface, "STARTER", (1015, 460), 18)
        self.row(surface, (170, 540, 860, 136), mine, at, marked, 94, 136)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (40, 66, 54), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    board = Board()
    board.brightness = "bright"
    for row, (color, front) in enumerate(((RED, 5), (CYAN, 3))):
        for i in range(7):
            place = (330 + row * 360, 800 - i * 98)
            if i in (front, front - 2):
                board.light(big, place, "dot", color, 44)
            else:
                pygame.draw.circle(big, WHITE, place, 14)
