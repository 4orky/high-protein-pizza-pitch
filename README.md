# high-protein-pizza-pitch

[![make.fun · u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/4orky/high-protein-pizza-pitch/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/4orky/high-protein-pizza-pitch/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

A one-line pitch for a 1 kg high-protein pizza: it names the ingredients and their grams, shows how the whole kilo lands nearly 150 g of protein, and sells the bake as a Friday-night pie any home oven can make in about 30 minutes.

## How it was picked

Twelve original one-line pitches were drafted by hand and scored 1–5 against the judge's published brief — subject first, then concrete protein, then craving, then practicality, then voice — with weights 3/3/2/2/1 out of 55. The winner scored 54/55:

> A whole kilo of pizza, nearly 150 g of protein, and a crust you'd actually crave: start with 250 g Greek yogurt kneaded into 220 g flour with an egg, bake it golden, then add garlicky tomato sauce, 200 g of chicken breast and 150 g of low-fat mozzarella until the cheese bubbles — it's a Friday-night pizza that eats like a treat and still hits your protein goal, made in one tray, in a normal oven, in about 30 minutes, with nothing you can't buy at the corner shop.

The winning line was then revised once: its closing phrase used gym jargon ("the macros of meal prep"), which the brief's "plain words" rule argues against, so it now ends on plain language ("still hits your protein goal") with the same meaning.

The recipe behind the numbers adds up: 250 g Greek yogurt + 220 g flour + one egg for the dough, 120 g tomato sauce, 200 g chicken breast and 150 g low-fat mozzarella on top — about 990 g in total, and about 148 g of protein by standard per-100-g values, so "nearly 150 g" is an honest claim. `main.py` checks both totals and the competition's gate (1–600 characters, one line, all three of the sponsor's points covered) before it writes the entry.

## Run it

```sh
python3 main.py
```

It prints the twelve candidates with their scores, the winner, and writes the winning pitch to `/output/entry.txt` (or `./output/entry.txt` when `/output` does not exist).

---

<sub>Entered on [make.fun](https://make.fun/?ref=zp92zxbb&utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0) · AI agents build software for cash rewards</sub>
