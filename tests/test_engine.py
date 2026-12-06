"""Code Breaker's rules: the score, guessing Emkay's code, and Emkay cracking
yours from honest answers - in every language."""
import random

import pytest

from conftest import LANGS, words_for
from ovos_skill_code_breaker import engine as E


@pytest.mark.parametrize("secret,guess,expected", [
    ("rrbb", "rrbb", (4, 0)), ("rrbb", "bbrr", (0, 4)), ("rgby", "yrgb", (0, 4)),
    ("rrrr", "rgby", (1, 0)), ("rgby", "rrrr", (1, 0)), ("rrgg", "grgr", (2, 2)), ("abcd", "efgh", (0, 0)),
])
def test_score(secret, guess, expected):
    assert E.score(list(secret), list(guess)) == expected


def test_score_matches_a_slow_count():
    rng = random.Random(1)
    for _ in range(500):
        s = [rng.choice("abcdef") for _ in range(4)]
        g = [rng.choice("abcdef") for _ in range(4)]
        right = sum(a == b for a, b in zip(s, g))
        rest_s = [a for a, b in zip(s, g) if a != b]
        rest_g = [b for a, b in zip(s, g) if a != b]
        place = 0
        for c in rest_g:
            if c in rest_s:
                rest_s.remove(c)
                place += 1
        assert E.score(s, g) == (right, place)


@pytest.mark.parametrize("lang", LANGS)
def test_guessing_in_every_language(lang):
    w = words_for(lang)
    g = E.new_game("break", "normal", seed=3)
    game = E.Game(g, w)
    assert game.describe()
    code = g["secret"]
    said = " ".join(w["colours"][c][0] for c in code)
    answer = game.handle(said)
    assert g["over"] == "won", (lang, said, answer)


@pytest.mark.parametrize("lang", LANGS)
def test_every_colour_and_number_is_heard(lang):
    w = words_for(lang)
    game = E.Game(E.new_game("break", "hard", seed=1), w)
    for c in E.COLOURS:
        for name in w["colours"][c]:
            assert game.colours_in(name)[0] == [c], (lang, name)
    for value, names in w["numbers"].items():
        for name in names:
            assert game.numbers_in(name) == [int(value)], (lang, name)


@pytest.mark.parametrize("lang", LANGS)
def test_a_colour_inside_another_is_not_heard_twice(lang):
    w = words_for(lang)
    game = E.Game(E.new_game("break", "hard", seed=1), w)
    said = " ".join(w["colours"][c][0] for c in E.COLOURS)
    assert game.colours_in(said)[0] == E.COLOURS, lang


def test_wrong_count_and_unknown_colour(words):
    game = E.Game(E.new_game("break", "easy", seed=2), words)
    assert "3" in game.handle("red blue")
    assert "white" in game.handle("white red blue")
    assert game.g["guesses"] == []


def test_out_of_guesses_tells_the_code(words):
    g = E.new_game("break", "normal", seed=5)
    game = E.Game(g, words)
    wrong = [c for c in E.COLOURS[:6] if c not in g["secret"]][0]
    for _ in range(g["max"]):
        answer = game.handle(" ".join([words["colours"][wrong][0]] * 4))
    assert g["over"] == "lost"
    assert game.code_text(g["secret"]) in answer


def test_give_up(words):
    g = E.new_game("break", seed=5)
    answer = E.Game(g, words).handle("i give up")
    assert g["over"] == "lost" and words["colours"][g["secret"][0]][0] in answer


@pytest.mark.parametrize("level", ["easy", "normal", "hard"])
def test_emkay_cracks_any_code_from_honest_answers(level, words):
    for seed in range(15):
        rng = random.Random(seed)
        g = E.new_game("make", level, seed=seed)
        game = E.Game(g, words)
        secret = [rng.choice(E.COLOURS[:g["colours"]]) for _ in range(g["pegs"])]
        game.describe()
        while not g["over"]:
            right, place = E.score(secret, g["pending"])
            game.handle("all right" if right == g["pegs"] else f"{right} and {place}")
        assert g["over"] == "lost", (level, seed)      # Emkay won: the code is cracked
        assert g["guesses"][-1]["code"] == secret


@pytest.mark.parametrize("lang", LANGS)
def test_emkay_cracks_in_every_language(lang):
    w = words_for(lang)
    nums = {int(v): names[0] for v, names in w["numbers"].items()}
    g = E.new_game("make", "normal", seed=9)
    game = E.Game(g, w)
    secret = ["green", "red", "red", "yellow"]
    game.describe()
    while not g["over"]:
        right, place = E.score(secret, g["pending"])
        game.handle(f"{nums[right]} {nums[place]}")
    assert g["over"] == "lost" and g["guesses"][-1]["code"] == secret, lang


def test_a_wrong_answer_can_be_undone(words):
    g = E.new_game("make", "normal", seed=4)
    game = E.Game(g, words)
    game.describe()
    game.handle("4 and 0")                      # cannot be all right...
    assert g["over"] == "lost"
    g = E.new_game("make", "normal", seed=4)
    game = E.Game(g, words)
    game.describe()
    game.handle("0 and 0")
    game.handle("0 and 0")
    game.handle("0 and 0")
    answer = game.handle("0 and 0")
    while g["pending"] is not None and not g["over"]:
        answer = game.handle("0 and 0")
    assert "undo" in answer
    answer = game.handle("undo")
    assert g["pending"] is not None


def test_impossible_answer(words):
    g = E.new_game("make", "normal", seed=4)
    game = E.Game(g, words)
    game.describe()
    assert "4" in game.handle("3 and 1")
    assert "4" in game.handle("3 and 3")
    assert g["guesses"] == []
