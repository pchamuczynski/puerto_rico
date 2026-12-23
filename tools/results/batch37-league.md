# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 100 | 26.7 +-4.2 | 35.29 | 50 | +3.3 +-6.7 | +0.5 | +0.36 +-0.58 |
| v16 | 100 | 23.3 +-4.0 | 34.93 | | | | |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v16 | 50 | 24.3 +-5.9 | 34.72 | | | | |
| v29 | 50 | 24.0 +-5.9 | 35.00 | 50 | -0.3 +-9.7 | -0.0 | +0.28 +-0.83 |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 50 | 29.3 +-6.0 | 35.58 | 50 | +7.0 +-9.4 | +0.7 | +0.44 +-0.85 |
| v16 | 50 | 22.3 +-5.5 | 35.14 | | | | |
# Rule check: v29 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.42 | 0.33 | -1.2 | **dropped** |
| middle | build Factory | bias +1 | 0.11 | 0.08 | +0.7 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.91 | 0.90 | -0.1 | **ignored** |
| middle | take Trader | bias -0.2 | 1.34 | 1.12 | -1.5 | **dropped** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +4.0 | **followed** |
| final | take Prospector | bias -0.3 | 0.18 | 0.44 | +3.6 | **followed** |
| final | take Craftsman | bias -0.3 | 0.19 | 0.43 | +3.4 | **followed** |
| final | take Captain | bias +0.6 | 0.74 | 0.52 | +2.3 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.10 | 0.21 | +2.2 | **followed** |
| final | build Large Market | bias -0.8 | 0.03 | 0.09 | +1.8 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.18 | 0.29 | +1.8 | **weak** |
| final | take Builder | bias +0.3 | 0.59 | 0.49 | +1.1 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.04 | 0.05 | -0.3 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias +0.2 | 0.60 | 0.60 | +0.0 | **dropped** |
| opening | take Trader | bias -0.2 | 0.54 | 0.38 | -1.3 | **dropped** |
| middle | build Factory | bias +1 | 0.12 | 0.08 | +0.7 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.84 | 0.94 | +0.6 | **weak** |
| middle | take Trader | bias -0.2 | 1.36 | 1.12 | -1.1 | **dropped** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.18 | +3.3 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.22 | +2.0 | **weak** |
| final | take Prospector | bias -0.3 | 0.18 | 0.36 | +1.8 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.16 | 0.30 | +1.6 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.04 | +1.4 | **weak** |
| final | take Captain | bias +0.6 | 0.72 | 0.56 | +1.2 | **weak** |
| final | take Craftsman | bias -0.3 | 0.20 | 0.30 | +1.1 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.04 | 0.04 | +0.0 | **dropped** |
| final | take Builder | bias +0.3 | 0.62 | 0.62 | +0.0 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.90 | +21.0 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.94 | 2.22 | +2.3 | **followed** |
| opening | take Trader | bias -0.2 | 0.30 | 0.28 | -0.2 | **dropped** |
| opening | take Mayor | bias -0.2 | 0.70 | 0.62 | -0.6 | **dropped** |
| middle | build Factory | bias +1 | 0.10 | 0.08 | +0.3 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.98 | 0.86 | -0.7 | **ignored** |
| middle | take Trader | bias -0.2 | 1.32 | 1.12 | -1.1 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.18 | 0.56 | +3.6 | **followed** |
| final | take Prospector | bias -0.3 | 0.18 | 0.52 | +3.3 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.10 | +2.3 | **followed** |
| final | take Captain | bias +0.6 | 0.76 | 0.48 | +2.0 | **followed** |
| final | take Builder | bias +0.3 | 0.56 | 0.36 | +1.7 | **weak** |
| final | build Large Market | bias -0.8 | 0.06 | 0.14 | +1.3 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.12 | 0.20 | +1.1 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.28 | +0.9 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.04 | 0.06 | -0.5 | **dropped** |

Summary (all groups): followed 12, weak 17, ignored 3, rare 0, indirect 0, dropped 11

