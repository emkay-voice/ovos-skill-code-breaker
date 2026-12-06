# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Code Breaker: the rules, without speech or pictures.

Two ways to play:

* "break": Emkay hides a code of colours (they may repeat) and you guess it,
  saying the colours in order. After each guess Emkay tells how many are the
  right colour in the right place, and how many more are a right colour in
  the wrong place.
* "make": you think of a code and Emkay guesses. You answer each guess with
  two numbers - right place, and right colour in the wrong place ("two and
  one"). Emkay only guesses codes that fit every answer so far; if none does,
  an answer was wrong, and "undo" takes the last one back.

The game is a plain dict (saved as JSON): mode, pegs, colours, max, secret
(break), guesses [{code, right, place}], pending (make: the guess Emkay
waits an answer for), over (None, "won" - you won - or "lost")."""
import itertools
import random
import re
import unicodedata

#: every colour, in the order a game takes them
COLOURS = ["red", "blue", "green", "yellow", "purple", "orange", "pink", "white"]
LEVELS = {"easy": (3, 4, 10), "normal": (4, 6, 10), "hard": (5, 8, 12)}   # pegs, colours, guesses


def normalize(text):
    text = unicodedata.normalize("NFKC", str(text or "")).lower()
    return " ".join(re.sub(r"[^\w\s]", " ", text).split())


def score(secret, guess):
    """(right colour, right place), (right colour, wrong place)."""
    right = sum(s == g for s, g in zip(secret, guess))
    common = sum(min(secret.count(c), guess.count(c)) for c in set(guess))
    return right, common - right


def new_game(mode="break", level="normal", seed=None):
    pegs, colours, max_guesses = LEVELS.get(level, LEVELS["normal"])
    rng = random.Random(seed)
    g = {"mode": mode, "level": level, "pegs": pegs, "colours": colours, "max": max_guesses,
         "guesses": [], "pending": None, "over": None, "seed": rng.randrange(1 << 30)}
    if mode == "break":
        g["secret"] = [rng.choice(COLOURS[:colours]) for _ in range(pegs)]
    return g


def candidates(g):
    """Every code that fits all answers so far (make mode)."""
    palette = COLOURS[:g["colours"]]
    for code in itertools.product(palette, repeat=g["pegs"]):
        if all(score(list(code), t["code"]) == (t["right"], t["place"]) for t in g["guesses"]):
            yield list(code)


def _spans(utterance, names):
    """(start, end, value) of the longest names found in what was said, in order."""
    said = f" {normalize(utterance)} "
    found = []
    for name, value in sorted(names, key=lambda n: -len(n[0])):
        if not name:
            continue
        for m in re.finditer(rf"(?<= ){re.escape(name)}(?= )", said):
            if not any(a < m.end() and m.start() < b for a, b, _ in found):
                found.append((m.start(), m.end(), value))
    return [v for _, _, v in sorted(found)]


class Game:
    """A game and the words of the language it is played in."""

    def __init__(self, g, words):
        self.g = g
        self.words = words

    # -- words ---------------------------------------------------------------------

    def say(self, key, **values):
        text = self.words["say"][key]
        if isinstance(text, list):
            text = random.Random(len(self.g["guesses"])).choice(text)
        return text.format(**values)

    def _said(self, utterance, key):
        said = f" {normalize(utterance)} "
        return any(f" {normalize(w)} " in said for w in self.words.get(key, []))

    def colour_name(self, colour):
        return self.words["colours"][colour][0]

    def code_text(self, code):
        return ", ".join(self.colour_name(c) for c in code)

    def palette_text(self):
        names = [self.colour_name(c) for c in COLOURS[:self.g["colours"]]]
        return self.say("list", items=", ".join(names[:-1]), last=names[-1])

    def colours_in(self, utterance):
        """The colours said, in order ("red red blue green"), and those not in this game."""
        names = [(normalize(n), c) for c in COLOURS for n in self.words["colours"][c]]
        colours = _spans(utterance, names)
        palette = COLOURS[:self.g["colours"]]
        return colours, [c for c in colours if c not in palette]

    def numbers_in(self, utterance):
        """The numbers said, in order ("two and one", "2 1")."""
        names = [(normalize(n), int(v)) for v, spoken in self.words["numbers"].items() for n in spoken]
        names += [(v, int(v)) for v in self.words["numbers"]]
        return _spans(utterance, names)

    # -- telling ---------------------------------------------------------------------

    def feedback_text(self, right, place):
        if right == 0 and place == 0:
            return self.say("fb_none")
        return self.say("fb", right=right, place=place)

    def left(self):
        return self.g["max"] - len(self.g["guesses"])

    def describe(self):
        g = self.g
        if g["mode"] == "break":
            if not g["guesses"]:
                return self.say("rules_break", pegs=g["pegs"], colours=self.palette_text(), max=g["max"])
            last = g["guesses"][-1]
            return self.say("status_break", n=len(g["guesses"]), code=self.code_text(last["code"]),
                            feedback=self.feedback_text(last["right"], last["place"]), left=self.left())
        if not g["guesses"] and not g["pending"]:
            text = self.say("rules_make", pegs=g["pegs"], colours=self.palette_text(), max=g["max"])
            return text + " " + self._next_guess()
        if g["pending"]:
            return self.say("ask_again", code=self.code_text(g["pending"]))
        return self.say("no_code_fits")

    def history(self):
        g = self.g
        if not g["guesses"]:
            return self.say("no_guesses")
        return " ".join(self.say("history_line", n=i + 1, code=self.code_text(t["code"]),
                                 feedback=self.feedback_text(t["right"], t["place"]))
                        for i, t in enumerate(g["guesses"]))

    # -- a turn ----------------------------------------------------------------------

    def handle(self, utterance):
        g = self.g
        if self._said(utterance, "help"):
            return self.say("help_" + g["mode"], pegs=g["pegs"], colours=self.palette_text())
        if self._said(utterance, "history"):
            return self.history()
        if self._said(utterance, "colours_q"):
            return self.say("colours_are", colours=self.palette_text())
        if self._said(utterance, "left_q"):
            return self.say("left", left=self.left())
        if g["mode"] == "break":
            return self._break_turn(utterance)
        return self._make_turn(utterance)

    def _break_turn(self, utterance):
        g = self.g
        if self._said(utterance, "give_up"):
            g["over"] = "lost"
            return self.say("gave_up", code=self.code_text(g["secret"]))
        colours, unknown = self.colours_in(utterance)
        if unknown:
            return self.say("not_in_game", colour=self.colour_name(unknown[0]), colours=self.palette_text())
        if len(colours) != g["pegs"]:
            if not colours:
                return self.say("say_colours", pegs=g["pegs"])
            return self.say("wrong_count", got=len(colours), pegs=g["pegs"])
        right, place = score(g["secret"], colours)
        g["guesses"].append({"code": colours, "right": right, "place": place})
        echo = self.code_text(colours) + ". "
        if right == g["pegs"]:
            g["over"] = "won"
            return echo + self.say("cracked", n=len(g["guesses"]))
        if not self.left():
            g["over"] = "lost"
            return echo + self.feedback_text(right, place) + " " + self.say(
                "out_of_guesses", code=self.code_text(g["secret"]))
        return echo + self.feedback_text(right, place) + " " + self.say("left", left=self.left())

    def _next_guess(self):
        """Emkay's next guess: one that fits every answer (random among them)."""
        g = self.g
        rng = random.Random(g["seed"] + len(g["guesses"]))
        palette = COLOURS[:g["colours"]]
        if not g["guesses"]:
            # a first guess with pairs tells the most (as red red blue blue)
            g["pending"] = [palette[0]] * ((g["pegs"] + 1) // 2) + [palette[1]] * (g["pegs"] // 2)
        else:
            fits = list(candidates(g))
            if not fits:
                g["pending"] = None
                return self.say("no_code_fits")
            g["pending"] = rng.choice(fits)
        return self.say("my_guess", n=len(g["guesses"]) + 1, code=self.code_text(g["pending"]))

    def _make_turn(self, utterance):
        g = self.g
        if self._said(utterance, "undo"):
            if not g["guesses"]:
                return self.say("nothing_to_undo")
            g["guesses"].pop()
            return self.say("undone") + " " + self._next_guess()
        if g["pending"] is None:
            return self.say("no_code_fits")
        if self._said(utterance, "all_right"):
            right, place = g["pegs"], 0
        else:
            numbers = self.numbers_in(utterance)
            if not numbers:
                if self._said(utterance, "none_right"):
                    numbers = [0, 0]
                else:
                    return self.say("answer_how")
            right = numbers[0]
            place = numbers[1] if len(numbers) > 1 else 0
        if right + place > g["pegs"] or (right == g["pegs"] - 1 and place == 1):
            return self.say("cannot_be", pegs=g["pegs"])
        g["guesses"].append({"code": g["pending"], "right": right, "place": place})
        if right == g["pegs"]:
            g["over"] = "lost"
            g["pending"] = None
            return self.say("i_cracked", n=len(g["guesses"]))
        if not self.left():
            g["over"] = "won"
            g["pending"] = None
            return self.say("i_give_up")
        return self._next_guess()
