# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v16 | 100 | 26.5 +-4.4 | 32.99 | | | | |
| v29 | 100 | 23.5 +-4.2 | 33.70 | 50 | -3.0 +-7.1 | -0.4 | +0.71 +-0.53 |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v16 | 50 | 26.0 +-6.3 | 33.08 | | | | |
| v29 | 50 | 18.0 +-5.5 | 33.92 | 50 | -8.0 +-9.4 | -0.9 | +0.84 +-0.93 |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 50 | 29.0 +-6.4 | 33.48 | 50 | +2.0 +-10.5 | +0.2 | +0.58 +-0.80 |
| v16 | 50 | 27.0 +-6.3 | 32.90 | | | | |
# Rule check: v29 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.40 | 0.38 | -0.3 | **dropped** |
| middle | build Factory | bias +1 | 0.08 | 0.02 | +2.0 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.97 | 0.98 | +0.1 | **weak** |
| middle | take Trader | bias -0.2 | 1.13 | 1.14 | +0.1 | **dropped** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.13 | +3.8 | **followed** |
| final | build Large Market | bias -0.8 | 0.01 | 0.12 | +3.2 | **followed** |
| final | take Craftsman | bias -0.3 | 0.22 | 0.42 | +2.7 | **followed** |
| final | take Prospector | bias -0.3 | 0.24 | 0.40 | +2.1 | **followed** |
| final | take Captain | bias +0.6 | 0.69 | 0.51 | +2.0 | **weak** |
| final | take Builder | bias +0.3 | 0.58 | 0.43 | +1.8 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.11 | 0.17 | +1.2 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.26 | 0.33 | +1.0 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.13 | 0.11 | +0.4 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias +0.2 | 0.66 | 0.58 | +0.5 | **dropped** |
| opening | take Trader | bias -0.2 | 0.40 | 0.44 | +0.3 | **dropped** |
| middle | take Trader | bias -0.2 | 1.00 | 1.20 | +0.9 | **dropped** |
| middle | build Factory | bias +1 | 0.08 | 0.04 | +0.8 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.98 | 0.88 | -0.6 | **ignored** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +2.6 | **followed** |
| final | build Large Market | bias -0.8 | 0.00 | 0.10 | +2.3 | **followed** |
| final | take Prospector | bias -0.3 | 0.26 | 0.50 | +2.0 | **followed** |
| final | take Captain | bias +0.6 | 0.70 | 0.46 | +2.0 | **followed** |
| final | take Craftsman | bias -0.3 | 0.22 | 0.30 | +0.8 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.26 | 0.32 | +0.7 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.10 | 0.14 | +0.6 | **weak** |
| final | take Builder | bias +0.3 | 0.50 | 0.44 | +0.6 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.12 | 0.12 | +0.0 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.94 | +27.7 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.88 | 2.10 | +2.1 | **followed** |
| opening | take Mayor | bias -0.2 | 0.58 | 0.84 | +2.0 | **dropped** |
| opening | take Trader | bias -0.2 | 0.40 | 0.32 | -0.8 | **dropped** |
| middle | build Factory | bias +1 | 0.08 | 0.00 | +2.1 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.96 | 1.08 | +0.7 | **weak** |
| middle | take Trader | bias -0.2 | 1.26 | 1.08 | -0.9 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.22 | 0.54 | +2.9 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +2.8 | **followed** |
| final | build Large Market | bias -0.8 | 0.02 | 0.14 | +2.2 | **followed** |
| final | take Builder | bias +0.3 | 0.66 | 0.42 | +1.9 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.12 | 0.20 | +1.1 | **weak** |
| final | take Captain | bias +0.6 | 0.68 | 0.56 | +0.9 | **weak** |
| final | take Prospector | bias -0.3 | 0.22 | 0.30 | +0.9 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.26 | 0.34 | +0.8 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.14 | 0.10 | +0.6 | **dropped** |

Summary (all groups): followed 14, weak 17, ignored 1, rare 0, indirect 0, dropped 11

