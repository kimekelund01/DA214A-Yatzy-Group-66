"""Game logic for Yatzy."""

import random

from yatzy.scoring import bonus, cats, score


class Game:
    """Manages the state and logic of a Yatzy game."""

    def __init__(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = ""

    def new_game(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = "A new game. Press space to roll the dice."

    def roll(self):
        if self.r == 0:
            self.msg = "No rolls left: choose a category and press enter."
            return
        if self.is_finished() > 15:
            return
        for i in range(5):
            if not self.h[i]:
                self.d[i] = random.randint(1, 6)
        self.r = self.r - 1
        if self.r == 0:
            self.msg = "Choose a category and press enter."
        else:
            self.msg = "Hold dice with 1-5 and roll again, or score."

    def hold(self, i):
        # you can only hold after the first roll
        if self.r == 3:
            self.msg = "Roll the dice first."
        elif self.r == 0:
            self.msg = "No rolls left: choose a category."
        else:
            self.h[i] = not self.h[i]
            self.msg = ""

    def score(self, c):
        if self.r == 3:
            self.msg = "Roll the dice first."
            return False
        if c in self.sc:
            self.msg = c + " is already used. Choose another category."
            return False
        p = score(c, self.d)
        self.sc[c] = p
        if p == 0:
            self.msg = c + ": 0 points. A sacrifice."
        else:
            self.msg = c + ": " + str(p) + " points."
        # new turn
        self.turn = self.turn + 1
        self.r = 3
        self.h = [False, False, False, False, False]
        self.d = [0, 0, 0, 0, 0]
        return True

    def final_score(self):
        u = 0
        for x in cats[:6]:
            u = u + self.sc[x]
        tot = 0
        for x in self.sc:
            tot = tot + self.sc[x]
        b = bonus(u)
        tot = tot + b
        return tot, u, b > 0

    def sums(self):
        u = 0
        tot = 0
        for c in cats:
            if c in self.sc:
                tot = tot + self.sc[c]
                if c in cats[:6]:
                    u = u + self.sc[c]
        b = bonus(u)
        tot = tot + b
        return u, tot, b

    def possible_score(self, c):
        if self.r < 3:
            return score(c, self.d)
        return None

    def is_finished(self):
        return self.turn > 15
