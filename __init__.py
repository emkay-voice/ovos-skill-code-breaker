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

"""Code Breaker: crack a secret colour code by voice.

"Play Code Breaker" - Emkay hides a code of four colours and you guess it:
"red, blue, green, yellow". After each guess Emkay tells how many are in the
right place, and how many more are a right colour in the wrong place. Or the
other way round: "play Code Breaker, you guess" - you think of a code and
Emkay cracks it from your answers ("two and one"). Easy and hard games too.
The board is on the screen. The game is saved as you go - also for your
other devices with My Emkay. Made for Emkay, works on any OpenVoiceOS."""
from .boardgame import BoardGameSkill, normalize
from .engine import Game, new_game
from .picture import compose


class CodeBreakerSkill(BoardGameSkill):
    WORDS = "codebreaker.json"
    VOC = "codebreaker_skill"
    BUS = "codebreaker"
    URI = "codebreaker:game"
    ICON = "https://raw.githubusercontent.com/emkay-voice/ovos-skill-code-breaker/main/icon.png"
    BACKGROUND = "#0d1326"

    def new_game(self, utterance=""):
        words = self._words()
        said = f" {normalize(utterance)} "
        mode = "make" if self.match(utterance, "you_guess") else "break"
        level = "normal"
        for name, spoken in words.get("levels", {}).items():
            if any(f" {normalize(w)} " in said for w in spoken):
                level = name
        return new_game(mode, level)

    def wants_new(self, utterance):
        if not utterance:
            return False
        said = f" {normalize(utterance)} "
        levels = [w for spoken in self._words().get("levels", {}).values() for w in spoken]
        return self.match(utterance, "you_guess") or any(f" {normalize(w)} " in said for w in levels)

    def make_game(self, g):
        return Game(g, self._words())

    def picture(self, game, portrait):
        return compose(game.g, game.words, game.words["title"], portrait=portrait)

    def panel_status(self, g):
        words = self._words()
        mode = words.get("panel", {}).get("mode_" + g["mode"], g["mode"])
        return {"mode": mode, "guesses": f'{len(g["guesses"])} / {g["max"]}'}
