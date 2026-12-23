# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 100 | 27.3 +-4.4 | 34.85 | 50 | +4.7 +-6.9 | +0.7 | -0.30 +-0.49 |
| v16 | 100 | 22.7 +-4.0 | 35.15 | | | | |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 50 | 20.7 +-5.7 | 34.48 | 50 | +12.0 +-7.2 | +1.7 | +0.42 +-0.75 |
| v16 | 50 | 8.7 +-3.6 | 34.06 | | | | |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v16 | 50 | 36.7 +-6.5 | 36.24 | | | | |
| v29 | 50 | 34.0 +-6.6 | 35.22 | 50 | -2.7 +-11.5 | -0.2 | -1.02 +-0.84 |
# Rule check: v29 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.39 | 0.27 | -1.8 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.74 | 1.02 | +2.4 | **followed** |
| middle | take Trader | bias -0.2 | 1.12 | 1.25 | +0.9 | **dropped** |
| middle | build Factory | bias +1 | 0.07 | 0.06 | +0.3 | **weak** |
| final | take Craftsman | bias -0.3 | 0.20 | 0.51 | +3.8 | **followed** |
| final | take Captain | bias +0.6 | 0.77 | 0.44 | +3.5 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.09 | 0.21 | +2.4 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.01 | 0.07 | +2.2 | **followed** |
| final | build Large Market | bias -0.8 | 0.02 | 0.08 | +2.0 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.25 | 0.38 | +1.9 | **weak** |
| final | take Prospector | bias -0.3 | 0.22 | 0.35 | +1.7 | **weak** |
| final | take Builder | bias +0.3 | 0.59 | 0.46 | +1.4 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.14 | 0.08 | +1.4 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias +0.2 | 0.74 | 0.60 | +1.0 | **dropped** |
| opening | take Trader | bias -0.2 | 0.32 | 0.30 | -0.2 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.68 | 0.98 | +1.9 | **weak** |
| middle | build Factory | bias +1 | 0.10 | 0.08 | +0.3 | **weak** |
| middle | take Trader | bias -0.2 | 1.28 | 1.28 | -0.0 | **dropped** |
| final | take Captain | bias +0.6 | 0.72 | 0.40 | +2.4 | **followed** |
| final | take Craftsman | bias -0.3 | 0.12 | 0.36 | +2.4 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.22 | 0.40 | +1.9 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.06 | +1.8 | **weak** |
| final | take Prospector | bias -0.3 | 0.24 | 0.44 | +1.7 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.10 | 0.20 | +1.4 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.02 | 0.08 | +1.4 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.10 | 0.08 | +0.3 | **dropped** |
| final | take Builder | bias +0.3 | 0.56 | 0.54 | +0.2 | **weak** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.92 | +23.7 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.84 | 2.20 | +3.3 | **followed** |
| opening | take Mayor | bias -0.2 | 0.50 | 0.64 | +1.2 | **dropped** |
| opening | take Trader | bias -0.2 | 0.46 | 0.24 | -2.3 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.80 | 1.06 | +1.5 | **weak** |
| middle | take Trader | bias -0.2 | 0.96 | 1.22 | +1.4 | **dropped** |
| middle | build Factory | bias +1 | 0.04 | 0.04 | +0.0 | **ignored** |
| final | take Craftsman | bias -0.3 | 0.28 | 0.66 | +3.1 | **followed** |
| final | take Captain | bias +0.6 | 0.82 | 0.48 | +2.5 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.22 | +2.0 | **weak** |
| final | take Builder | bias +0.3 | 0.62 | 0.38 | +1.9 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.06 | +1.8 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.18 | 0.08 | +1.5 | **dropped** |
| final | build Large Market | bias -0.8 | 0.04 | 0.10 | +1.2 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.28 | 0.36 | +0.8 | **weak** |
| final | take Prospector | bias -0.3 | 0.20 | 0.26 | +0.6 | **weak** |

Summary (all groups): followed 11, weak 20, ignored 1, rare 0, indirect 0, dropped 11

