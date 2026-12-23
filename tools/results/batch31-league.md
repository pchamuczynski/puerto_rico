# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 100 | 26.5 +-4.2 | 34.85 | 50 | +3.0 +-6.8 | +0.4 | +0.29 +-0.69 |
| v16 | 100 | 23.5 +-3.9 | 34.56 | | | | |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 50 | 33.0 +-6.3 | 34.90 | 50 | +9.0 +-10.0 | +0.9 | +0.80 +-1.15 |
| v16 | 50 | 24.0 +-5.6 | 34.10 | | | | |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v16 | 50 | 23.0 +-5.6 | 35.02 | | | | |
| v29 | 50 | 20.0 +-5.3 | 34.80 | 50 | -3.0 +-8.7 | -0.3 | -0.22 +-0.92 |
# Rule check: v29 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.44 | 0.25 | -2.7 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.82 | 1.05 | +1.8 | **weak** |
| middle | build Factory | bias +1 | 0.10 | 0.06 | +1.0 | **weak** |
| middle | take Trader | bias -0.2 | 1.34 | 1.22 | -0.8 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.15 | 0.47 | +4.5 | **followed** |
| final | take Prospector | bias -0.3 | 0.15 | 0.46 | +4.3 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +3.7 | **followed** |
| final | take Captain | bias +0.6 | 0.79 | 0.49 | +3.1 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.22 | +2.8 | **followed** |
| final | take Builder | bias +0.3 | 0.63 | 0.44 | +2.0 | **weak** |
| final | build Large Market | bias -0.8 | 0.02 | 0.08 | +2.0 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.32 | +1.8 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.10 | 0.09 | +0.2 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias +0.2 | 0.50 | 0.62 | -0.8 | **dropped** |
| opening | take Trader | bias -0.2 | 0.48 | 0.24 | -2.6 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.64 | 1.08 | +2.5 | **followed** |
| middle | build Factory | bias +1 | 0.14 | 0.10 | +0.6 | **weak** |
| middle | take Trader | bias -0.2 | 1.30 | 1.24 | -0.3 | **dropped** |
| final | take Prospector | bias -0.3 | 0.10 | 0.38 | +3.1 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.06 | 0.28 | +3.0 | **followed** |
| final | take Captain | bias +0.6 | 0.82 | 0.44 | +2.8 | **followed** |
| final | take Craftsman | bias -0.3 | 0.16 | 0.44 | +2.8 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.38 | +1.9 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.06 | +1.8 | **weak** |
| final | build Large Market | bias -0.8 | 0.02 | 0.06 | +1.0 | **weak** |
| final | take Builder | bias +0.3 | 0.54 | 0.48 | +0.4 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.12 | 0.10 | +0.3 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.94 | +27.7 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.98 | 2.44 | +3.8 | **followed** |
| opening | take Mayor | bias -0.2 | 0.60 | 0.66 | +0.5 | **dropped** |
| opening | take Trader | bias -0.2 | 0.40 | 0.26 | -1.4 | **dropped** |
| middle | build Factory | bias +1 | 0.06 | 0.02 | +1.0 | **weak** |
| middle | plant Sugar | bias -0.5 | 1.00 | 1.02 | +0.1 | **weak** |
| middle | take Trader | bias -0.2 | 1.38 | 1.20 | -0.8 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.14 | 0.50 | +3.6 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.18 | +3.3 | **followed** |
| final | take Prospector | bias -0.3 | 0.20 | 0.54 | +3.1 | **followed** |
| final | take Builder | bias +0.3 | 0.72 | 0.40 | +2.4 | **followed** |
| final | build Large Market | bias -0.8 | 0.02 | 0.10 | +1.7 | **weak** |
| final | take Captain | bias +0.6 | 0.76 | 0.54 | +1.6 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.10 | 0.16 | +0.9 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.26 | +0.7 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.08 | 0.08 | +0.0 | **dropped** |

Summary (all groups): followed 16, weak 16, ignored 0, rare 0, indirect 0, dropped 11

