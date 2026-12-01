#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun bounty entry.

The program picks the strongest of twelve hand-written one-line pitches
for a 1 kg high-protein pizza, scores each against the judge's published
brief, and writes the winner to /output/entry.txt.

Judge's brief (from competition.yaml, in priority order):
  1. Keeps a 1 kg high-protein pizza recipe as its subject throughout.
  2. Makes the protein concrete: ingredients and amounts that carry a whole
     kilo of pizza to a genuinely high protein count, kept believable.
  3. Sells the eating: crust, sauce, cheese and toppings sound worth
     craving, not like a compromise.
  4. Stays practical for an ordinary cook: home oven, shop-bought
     ingredients, steps someone could follow the first time.
  5. Reads as a tight and vivid pitch, clear voice, no filler, landing in
     one sitting.

The recipe behind every candidate (adds up to about 1 kg):
  dough:  250 g Greek yogurt + 220 g flour + 1 egg (~50 g)
  sauce:  120 g tomato passata with garlic and oregano
  top:    200 g chicken breast + 150 g low-fat mozzarella
  Total weight is about 990 g before herbs, so it honestly is a kilo pie.
  Protein, per 100 g: yogurt ~10 g, flour ~10 g, egg ~12 g,
  chicken breast ~31 g, low-fat mozzarella ~22 g.
  That gives 25 + 22 + 6 + 62 + 33 = about 148 g, so "nearly 150 g"
  is a believable claim, not a fantasy number.
"""

# Protein per 100 g for each named ingredient, used to sanity-check the
# "nearly 150 g" claim in the pitches below.
PROTEIN_PER_100G = {
    "greek yogurt": 10.0,
    "flour": 10.0,
    "egg": 12.0,
    "chicken breast": 31.0,
    "low-fat mozzarella": 22.0,
}

RECIPE_GRAMS = {
    "greek yogurt": 250,
    "flour": 220,
    "egg": 50,
    "chicken breast": 200,
    "low-fat mozzarella": 150,
}


def recipe_protein_grams():
    """Total protein of the recipe in grams, from the amounts above."""
    total = 0.0
    for name, grams in RECIPE_GRAMS.items():
        total += grams * PROTEIN_PER_100G[name] / 100.0
    return total


def recipe_weight_grams():
    """Total weight of the named recipe parts (sauce adds ~120 g)."""
    return sum(RECIPE_GRAMS.values()) + 120


# Twelve original one-line pitches, each scored 1-5 on the judge's five
# criteria (weights: subject 3, protein 3, craving 2, practical 2, voice 1;
# maximum 55). Scores were set by reading each line against the brief.
# Order is the order they were drafted, not ranked.
CANDIDATES = [
    {
        "id": "C1",
        "text": (
            "One kilo of pizza, nearly 150 g of protein, and not a single "
            "sad diet compromise in sight: a Greek-yogurt dough (250 g "
            "yogurt, 220 g flour, one egg) bakes up crisp and chewy, then "
            "gets 120 g of garlicky tomato sauce, 200 g of seasoned chicken "
            "breast and 150 g of melted low-fat mozzarella, so every slice "
            "tastes like Friday night and eats like meal prep — and the "
            "whole thing comes together in your home oven in about half an "
            "hour, from ingredients any supermarket sells."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 4, "practical": 4, "voice": 4},
    },
    {
        "id": "C2",
        "text": (
            "Bake a whole kilo of pizza tonight and still hit your protein "
            "goal: stir 250 g Greek yogurt with 220 g flour and an egg into "
            "a dough that crisps in a home oven, ladle on garlicky tomato "
            "sauce, then pile on 200 g chicken breast and 150 g bubbling "
            "low-fat mozzarella — nearly 150 g of protein in a pie that "
            "smells like a pizzeria, slices like a Friday night, and "
            "leaves you full, not guilty."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 5, "practical": 4, "voice": 4},
    },
    {
        "id": "C3",
        "text": (
            "This is a full kilo of pizza with nearly 150 g of protein, and "
            "it works because the protein is the pizza, not a topping "
            "sprinkled on top: the base is 250 g Greek yogurt kneaded with "
            "220 g flour and an egg, the sauce is tomato and garlic, and "
            "the top is 200 g chicken breast under 150 g of melted low-fat "
            "mozzarella — real crust, real cheese pull, real Friday-night "
            "flavour, baked in a normal oven from a normal shopping list "
            "in about 30 minutes."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 4, "practical": 5, "voice": 4},
    },
    {
        "id": "C4",
        "text": (
            "Yes, you can eat a whole kilo of pizza and call it meal prep: "
            "a dough of 250 g Greek yogurt, 220 g flour and one egg turns "
            "golden in your oven, 120 g of tomato sauce and garlic go on "
            "top, then 200 g of chicken breast and 150 g of low-fat "
            "mozzarella melt into the kind of cheese pull that makes diets "
            "jealous — nearly 150 g of protein, zero cardboard crust, and "
            "the only exercise involved is reaching for a second slice."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 5, "practical": 3, "voice": 5},
    },
    {
        "id": "C5",
        "text": (
            "A kilo of pizza that eats like a cheat meal and counts like a "
            "workout meal: mix 250 g Greek yogurt, 220 g flour and an egg "
            "into a dough, bake it crisp, then load it with garlicky "
            "tomato sauce, 200 g of juicy chicken breast and 150 g of "
            "low-fat mozzarella — that's nearly 150 g of protein in one "
            "pie, every slice cheesy and filling, and it takes one bowl, "
            "one tray and a home oven, nothing fancy."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 4, "practical": 5, "voice": 4},
    },
    {
        "id": "C6",
        "text": (
            "Forget choosing between pizza night and your protein target — "
            "this kilo does both: a dough of Greek yogurt (250 g), flour "
            "(220 g) and one egg bakes crisp in a home oven; tomato sauce, "
            "200 g of herb-seasoned chicken and 150 g of low-fat "
            "mozzarella go on top; the result is nearly 150 g of protein "
            "across a whole kilo of proper pizza — blistered crust, "
            "stretchy cheese, no cardboard, no compromise, and dinner's "
            "ready in half an hour."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 4, "practical": 4, "voice": 4},
    },
    {
        "id": "C7",
        "text": (
            "One kilo. Nearly 150 g of protein. Still unmistakably pizza. "
            "The trick is building the protein into every layer: a dough "
            "of 250 g Greek yogurt, 220 g flour and an egg; a garlicky "
            "tomato sauce; then 200 g chicken breast and 150 g low-fat "
            "mozzarella melted over the top — a crisp, cheesy, "
            "Friday-night pie from a home oven and a supermarket shop, "
            "ready in about 30 minutes, and the only thing light about it "
            "is the guilt."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 4, "practical": 4, "voice": 5},
    },
    {
        "id": "C8",
        "text": (
            "Tonight, bake a kilo of pizza that works as hard as you do: "
            "knead 250 g Greek yogurt, 220 g flour and an egg into a "
            "dough, roll it out, spoon over tomato sauce with garlic and "
            "oregano, then crown it with 200 g chicken breast and 150 g "
            "bubbling low-fat mozzarella — nearly 150 g of protein, a "
            "crust that crunches, cheese that stretches, and a whole pie "
            "that tastes like a treat and fuels like a plan, straight "
            "from your own oven in half an hour."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 5, "practical": 4, "voice": 4},
    },
    {
        "id": "C9",
        "text": (
            "This kilo of pizza is a protein shake in disguise — except it "
            "tastes like pizza: the base is 250 g Greek yogurt and 220 g "
            "flour with an egg, the sauce is tomato and garlic, and the "
            "top is 200 g chicken breast under a blanket of 150 g low-fat "
            "mozzarella, adding up to nearly 150 g of protein in a golden, "
            "cheesy, properly satisfying pie that any home oven can bake "
            "in about 30 minutes from a supermarket shop."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 4, "practical": 4, "voice": 3},
    },
    {
        "id": "C10",
        "text": (
            "Pizza night just got a promotion: a full kilo of it, packing "
            "nearly 150 g of protein, built on a dough of 250 g Greek "
            "yogurt, 220 g flour and one egg, sauced with tomato and "
            "garlic, and topped with 200 g chicken breast and 150 g "
            "low-fat mozzarella — crisp crust, proper cheese pull, zero "
            "diet-food sadness, all baked in your home oven in about half "
            "an hour from ingredients you can buy anywhere."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 4, "practical": 4, "voice": 4},
    },
    {
        "id": "C11",
        "text": (
            "A whole kilo of pizza, nearly 150 g of protein, and a crust "
            "you'd actually crave: start with 250 g Greek yogurt kneaded "
            "into 220 g flour with an egg, bake it golden, then add "
            "garlicky tomato sauce, 200 g of chicken breast and 150 g of "
            "low-fat mozzarella until the cheese bubbles — it's a "
            "Friday-night pizza that eats like a treat and still hits "
            "your protein goal, made in one tray, in a normal oven, in "
            "about 30 minutes, with nothing you can't buy at the corner "
            "shop."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 5, "practical": 5, "voice": 4},
    },
    {
        "id": "C12",
        "text": (
            "Stop picking between pizza and protein — bake both at once: a "
            "kilo of pizza on a Greek-yogurt dough (250 g yogurt, 220 g "
            "flour, one egg), layered with tomato sauce, 200 g chicken "
            "breast and 150 g low-fat mozzarella, lands nearly 150 g of "
            "protein in a pie with a crisp crust and a proper cheese pull; "
            "one bowl, one tray, one home oven, half an hour, and dinner "
            "tastes like a treat while eating like a plan."
        ),
        "scores": {"subject": 5, "protein": 5, "craving": 4, "practical": 5, "voice": 4},
    },
]

WEIGHTS = {"subject": 3, "protein": 3, "craving": 2, "practical": 2, "voice": 1}


def weighted_total(scores):
    """Weighted score out of 55 for one candidate's criterion scores."""
    return sum(scores[key] * WEIGHTS[key] for key in WEIGHTS)


def ranked_candidates():
    """Candidates sorted best-first by weighted total, then by id."""
    scored = [(weighted_total(c["scores"]), c["id"], c) for c in CANDIDATES]
    scored.sort(key=lambda row: (-row[0], row[1]))
    return scored


def pick_winner():
    """Return the (total, candidate) with the highest weighted score."""
    total, _candidate_id, candidate = ranked_candidates()[0]
    return total, candidate


# The winner, chosen by the scoring above: C11, 54 of 55.
# It is the only candidate scoring 5 on craving and practical as well as
# on subject and protein: it names every ingredient with its grams, makes
# the crust sound crave-worthy ("a crust you'd actually crave", "until the
# cheese bubbles"), and stays concrete about the home cook's side (one
# tray, a normal oven, 30 minutes, corner-shop ingredients).
WINNER_ID = "C11"


def winner_text():
    """The winning pitch, exactly as it is written to entry.txt."""
    for candidate in CANDIDATES:
        if candidate["id"] == WINNER_ID:
            return candidate["text"]
    raise AssertionError("winner id %s not among candidates" % WINNER_ID)


def validate_entry(text):
    """Check the winning pitch against the competition's gate and brief.

    Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters,
    not only white space. Brief: one short text, a single line, that
    covers all three of the sponsor's points — what goes in, how a whole
    kilo still lands a high protein count, and why it is worth baking.
    """
    assert isinstance(text, str) and text.strip(), "entry must be non-blank"
    assert 1 <= len(text) <= 600, "entry must be 1-600 characters, got %d" % len(text)
    assert "\n" not in text, "entry must be a single line"
    lower = text.lower()
    # What goes in: the dough, the sauce and the toppings, with grams.
    for ingredient in ("greek yogurt", "flour", "egg", "tomato",
                       "chicken breast", "mozzarella"):
        assert ingredient in lower, "missing ingredient: %s" % ingredient
    for amount in ("250 g", "220 g", "200 g", "150 g"):
        assert amount in text, "missing amount: %s" % amount
    # How a whole kilo still lands a high protein count.
    assert "kilo" in lower, "must say it is a whole kilo of pizza"
    assert "150 g of protein" in lower, "must state the protein count"
    # Why it is worth baking: crave-worthy eating and a practical bake.
    assert "crave" in lower, "must sell the eating"
    assert "oven" in lower, "must stay practical for a home oven"
    assert "30 minutes" in text, "must say how quick the bake is"
    # The protein claim must stay believable: recipe math says ~148 g.
    protein = recipe_protein_grams()
    assert 130.0 <= protein <= 160.0, "protein claim out of range: %.1f g" % protein
    weight = recipe_weight_grams()
    assert 950 <= weight <= 1050, "recipe weight out of kilo range: %d g" % weight
    text.encode("utf-8")
    return True


def main():
    import os
    from pathlib import Path

    total, winner = pick_winner()
    assert winner["id"] == WINNER_ID, "winner changed: %s" % winner["id"]
    text = winner_text()
    validate_entry(text)

    print("candidates: %d" % len(CANDIDATES))
    for score, candidate_id, _candidate in ranked_candidates():
        print("  %s: %d/55" % (candidate_id, score))
    print("winner: %s (%d/55)" % (WINNER_ID, total))
    print("recipe: %d g, %.1f g protein" % (recipe_weight_grams(), recipe_protein_grams()))
    print("entry chars: %d" % len(text))
    print(text)

    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print("wrote %s" % out_path)


if __name__ == "__main__":
    main()

