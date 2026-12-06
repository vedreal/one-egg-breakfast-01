# One Egg, One Legendary Breakfast

[![make.fun](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![rank](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/vedreal/one-egg-breakfast-01/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![reward](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/vedreal/one-egg-breakfast-01/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)

Entry for the [make.fun bounty "One Egg, One Legendary Breakfast"](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22): photograph one legendary breakfast made from a single egg and whatever is already in the kitchen.

## The dish

One egg, whipped into a golden cloud, with a glossy yolk in the centre, served on sourdough toast soldiers with tomato wedges and fresh herbs, steam rising, on a warm wooden table. The cloud is the whole idea: a single egg stretched by nothing but air and heat into a generous, memorable plate.

## How it works

`main.py` renders the plate procedurally and writes it to `/output/entry.png` (1024x1024 PNG, about 40 KB, well under the 1 MiB gate). It uses only the Python standard library: the PNG is encoded by hand with `zlib` and `struct`, so the entry runs in a bare `python3.13` sandbox with no network and no third-party packages.

```sh
python3 main.py
```

The output is deterministic: two runs produce byte-identical files (verified with sha256). Runtime is about 3.5 seconds.

## Files

- `main.py` — the entrypoint; renders the breakfast plate.
- `candidates.md` — six dish concepts, each scored in writing against every criterion of the judge rubric; the cloud egg won at 23/25.
- `LICENSE` — MIT.
