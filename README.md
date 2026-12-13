# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-code-breaker/main/icon.png' card_color='#134E4A' width='50' height='50' style='vertical-align:bottom'/> Code Breaker

**Crack a secret colour code by voice.** Emkay hides a code of four colours, and you guess it:
*"red, blue, green, yellow"*. After each guess Emkay tells you how many are in the right place, and
how many more are a right colour in the wrong place. Or turn it round, and let Emkay crack *your*
code. The board is on the screen. Made for [Emkay](https://emkay.ai), works on any OpenVoiceOS.

<img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-code-breaker/main/screenshot.png' alt='Code Breaker on a lying screen' height='300'/> <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-code-breaker/main/screenshot-portrait.png' alt='Code Breaker on a standing screen' height='300'/>

## Examples

```
"play Code Breaker"                 "start Code Breaker over"
"red, red, blue, green"             "what have I guessed?"
"how many guesses are left?"        "which colours are there?"
"I give up"                         "help"   "show the rules"
"play Code Breaker, you guess"      "two and one"   "none"   "all right"   "undo"
"play an easy Code Breaker"         "play a hard Code Breaker"
"stop playing"

"spil Kodeknækker", "rød, blå, grøn, gul", "spil Kodeknækker, du gætter", "to og en",
"hvad har jeg gættet", "vis reglerne", "jeg giver op", "stop spillet"                     (Danish)
```

While you play, everything you say goes to the game first – before any other skill – until you
say *stop* or *stop playing* (the game is saved), or a few minutes pass in silence.

## How it plays

*"Show the rules"* puts the rules on the screen as a page of their own, and Emkay reads them – so
everybody at the table plays by the same rules. They are on the skill's page in the control panel too.

**You crack Emkay's code.** Say the colours in order. Colours can come more than once. The answer:

- **right place** (gold pins on the screen): the right colour in the right place,
- **right colour, wrong place** (white rings): a colour that is in the code, but somewhere else.

You have 10 guesses. Ask what you have guessed so far, or say *I give up* to hear the code.

**Emkay cracks your code.** *"Play Code Breaker, you guess"* – think of a code (write it down!), and
answer each of Emkay's guesses with two numbers: right place, and right colour in the wrong place
(*"two and one"*, *"none"*, *"all right"*). Emkay only ever guesses codes that fit every answer you
have given, and usually cracks a code in four to six guesses. If no code fits, one of your answers
was wrong – *undo* takes the last one back.

| Game | Colours in the code | Colours to choose from | Guesses |
|---|---|---|---|
| easy | 3 | 4 | 10 |
| normal | 4 | 6 | 10 |
| hard | 5 | 8 | 12 |

## "Play ..." and OCP

OpenVoiceOS lets its media player (OCP) answer every *play ...*. So Code Breaker is a common play
skill too: when OCP searches for "Code Breaker", the skill answers with the game
(`MediaType.GAME`), and OCP hands it over. When the game ends, OCP is told, so *pause*, *next* and
*play* are the music's again. Without OCP, the skill's own *play* intent does the same.

## Saved as you go

After every turn the game is saved – on the device, and with My Emkay for your other devices too.
*Stop playing*, and *play Code Breaker* goes on where you were. *Start Code Breaker over* starts
again.

## Pictures

The board is drawn as you play: a row of glossy pegs for every guess, the answer pins beside it,
the hidden code on top (shown when the game is over), and the colours of the game with their names –
so even a child who cannot read the colour names can see them. It is one plain SVG, so it shows on
every screen, the Mark II's too. On a standing screen – Emkay on a phone – the board stands too.

There is no background music: it is a game to think in.

## Settings

In the control panel (*Code Breaker*, under Everyday): the game on now or the saved one, start it on
the device, start over, stop – and:

- **Show pictures** – on.
- **Layout** – `auto` (as the screen stands), `portrait` or `landscape`.

**Time to think** (`answer_seconds`, 60 seconds): your move is heard without the wake word,
however long you think – the listener's hybrid mode, through [ovos-patient-listening](https://github.com/emkay-voice/ovos-patient-listening). After a quiet while it says "take your time", then "are you
still there?", and then the game waits, saved, for the wake word.

## For developers

The game (`engine.py`) is plain Python with no OVOS in it:
`Game(new_game("break"), words).handle("red blue green yellow")`. The game is a small dict that is
saved as JSON. The words of each language are in `locale/<lang>/codebreaker.json`.
`boardgame.py` is what every board game of emkay-voice does the same way – OCP, converse, stop,
saving, the screen and the control panel – and is the same file in all of them.

## Languages

Catalan, Danish, Dutch, English, French, Galician, German, Italian, Norwegian (bokmål), Portuguese
(Brazil and Portugal), Spanish, Swedish and Basque. Everything except English and Danish is machine
translated and only loosely read through by a native Dane – corrections are very welcome.

## Category

**Entertainment**

## Tags

#game #boardgame #logic #kids #emkay

## Questions and ideas

Ask, share an idea or show what you made in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-skill-code-breaker/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
