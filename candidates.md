# Candidate dish concepts — One Egg, One Legendary Breakfast

Judge rubric (competition.yaml, most important first):
1. Plated breakfast from ONE egg + kitchen ingredients, a finished legendary breakfast (not a snack, drink, or bare ingredient).
2. Appetite appeal: colour, gloss, texture, steam, yolk/white cooked to a delicious point.
3. Resourceful stretch of one egg by plain kitchen ingredients: clever and generous, not thin or padded.
4. Idea strength: distinct and memorable, not a common plate with something added.
5. Craft of plate/photo: composition, light, focus, styling that serves the food.

Scoring: each criterion /5, total /25. The program renders the dish procedurally
(pure Python stdlib PNG writer, no network, no photo assets), so renderability is
noted but does not change the score.

## A. Sunny-side-up egg on sourdough, tomato + herbs, rustic plate, steam
- C1: 5 — the classic finished one-egg breakfast, unmistakable.
- C2: 5 — glossy yolk, glistening white, steam, golden toast.
- C3: 3 — the egg is not really stretched; it just sits on toast.
- C4: 2 — the most common one-egg plate there is.
- C5: 4 — warm light and a clean plate carry it.
- TOTAL: 19/25

## B. Cloud egg: one egg whipped into a golden cloud, glossy yolk in the centre, on toast with tomato + herbs
- C1: 5 — unmistakably one egg, plated as a finished breakfast.
- C2: 4 — glossy yolk centre, golden toasted tips; slightly less "fried" gloss than A.
- C3: 5 — one egg whipped into a big generous cloud: the stretch IS the dish.
- C4: 5 — distinct and memorable; almost nobody serves a cloud egg.
- C5: 4 — a tall white cloud gives strong composition and light play.
- TOTAL: 23/25

## C. Egg-in-a-hole ("egg in a basket") toast, tomato + herbs
- C1: 5 — a finished one-egg breakfast, egg visibly inside the toast.
- C2: 4 — yolk visible in the hole, golden toast, decent gloss.
- C3: 4 — the egg fills the toast cleverly, but the stretch is modest.
- C4: 3 — a known trick; memorable-ish, but many cooks know it.
- C5: 4 — neat geometry, easy to light well.
- TOTAL: 20/25

## D. One-egg shakshuka: single egg poached in spiced tomato-pepper sauce, bread for dipping
- C1: 5 — a finished breakfast, egg clearly the star of the pan.
- C2: 5 — sauce gloss, runny yolk, steam, deep red colour.
- C3: 5 — one egg made generous by a whole pan of sauce and bread.
- C4: 4 — distinct and less common than a fried egg, though shakshuka is known.
- C5: 4 — rich colour contrast, rustic pan styling.
- TOTAL: 23/25

## E. One-egg rolled omelette (tamagoyaki-style), sliced, with toast and tomato
- C1: 4 — reads as an omelette breakfast, but the egg is less visible as one egg.
- C2: 4 — golden layers look good, but no glossy yolk moment.
- C3: 4 — rolling stretches the egg, but it reads as a small portion.
- C4: 3 — neat, but a rolled omelette is a familiar plate.
- C5: 4 — clean slices, tidy composition.
- TOTAL: 19/25

## F. "Sunrise" plate: fried egg yolk as a sun over crispy potato hash, toast soldiers
- C1: 5 — a full plated breakfast, egg front and centre.
- C2: 4 — yolk sun is appetising, hash is golden and crisp.
- C3: 4 — potato stretches the egg into a full plate.
- C4: 4 — the sunrise framing is a memorable visual idea.
- C5: 4 — strong composition, warm morning light.
- TOTAL: 21/25

## Decision
B and D tie at 23/25. Tie-break is renderability in pure procedural pixels:
- D's chunky tomato-pepper sauce risks reading as "a bowl of red stew" at a glance,
  which endangers C1, the most important criterion.
- B's golden-white cloud with a glossy yolk reads as an egg instantly, and the
  "one egg made huge" story is legible in one look. It is also the most renderable
  with shaded overlapping spheres.
- CHOSEN: B — Cloud egg on sourdough, tomato wedges, herbs, steam, caption
  "ONE EGG, ONE LEGENDARY BREAKFAST" (text addressed to the judge is allowed).
- Chosen score: 23/25.
