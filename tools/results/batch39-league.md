# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v16 | 100 | 25.7 +-4.3 | 32.78 | | | | |
| v29 | 100 | 24.3 +-4.2 | 33.83 | 50 | -1.3 +-6.9 | -0.2 | +1.05 +-0.83 |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v16 | 50 | 31.7 +-6.5 | 32.80 | | | | |
| v29 | 50 | 21.0 +-5.7 | 32.40 | 50 | -10.7 +-10.1 | -1.1 | -0.40 +-1.23 |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 50 | 27.7 +-6.2 | 35.26 | 50 | +8.0 +-9.5 | +0.8 | +2.50 +-1.01 |
| v16 | 50 | 19.7 +-5.5 | 32.76 | | | | |
# Rule check: v29 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.36 | 0.31 | -0.7 | **dropped** |
| middle | build Factory | bias +1 | 0.11 | 0.04 | +1.9 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.80 | 0.93 | +1.1 | **weak** |
| middle | take Trader | bias -0.2 | 1.23 | 1.24 | +0.1 | **dropped** |
| final | take Prospector | bias -0.3 | 0.16 | 0.52 | +4.8 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +4.0 | **followed** |
| final | build Large Market | bias -0.8 | 0.01 | 0.14 | +3.6 | **followed** |
| final | take Craftsman | bias -0.3 | 0.19 | 0.45 | +3.5 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.07 | 0.23 | +3.2 | **followed** |
| final | take Builder | bias +0.3 | 0.63 | 0.40 | +2.6 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.21 | 0.33 | +1.9 | **weak** |
| final | take Captain | bias +0.6 | 0.67 | 0.56 | +1.1 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.12 | 0.08 | +0.9 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.40 | 0.30 | -1.0 | **dropped** |
| opening | take Prospector | bias +0.2 | 0.40 | 0.68 | -2.0 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.70 | 0.96 | +1.5 | **weak** |
| middle | build Factory | bias +1 | 0.14 | 0.06 | +1.3 | **weak** |
| middle | take Trader | bias -0.2 | 1.16 | 1.26 | +0.5 | **dropped** |
| final | take Prospector | bias -0.3 | 0.12 | 0.50 | +3.9 | **followed** |
| final | take Builder | bias +0.3 | 0.80 | 0.36 | +3.4 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +2.6 | **followed** |
| final | build Large Market | bias -0.8 | 0.00 | 0.12 | +2.6 | **followed** |
| final | take Craftsman | bias -0.3 | 0.20 | 0.40 | +1.9 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.16 | +1.2 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.26 | +0.7 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.08 | 0.10 | -0.3 | **dropped** |
| final | take Captain | bias +0.6 | 0.56 | 0.64 | -0.6 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.88 | +19.0 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.88 | 2.26 | +3.1 | **followed** |
| opening | take Mayor | bias -0.2 | 0.68 | 0.70 | +0.1 | **dropped** |
| opening | take Trader | bias -0.2 | 0.32 | 0.32 | -0.0 | **dropped** |
| middle | build Factory | bias +1 | 0.08 | 0.02 | +1.4 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.90 | 0.90 | -0.0 | **ignored** |
| middle | take Trader | bias -0.2 | 1.30 | 1.22 | -0.4 | **dropped** |
| final | build Coffee Roaster | bias -1 | 0.06 | 0.30 | +3.3 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.16 | +3.1 | **followed** |
| final | take Craftsman | bias -0.3 | 0.18 | 0.50 | +3.0 | **followed** |
| final | take Prospector | bias -0.3 | 0.20 | 0.54 | +3.0 | **followed** |
| final | build Large Market | bias -0.8 | 0.02 | 0.16 | +2.5 | **followed** |
| final | take Captain | bias +0.6 | 0.78 | 0.48 | +2.1 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.22 | 0.40 | +1.9 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.16 | 0.06 | +1.6 | **dropped** |
| final | take Builder | bias +0.3 | 0.46 | 0.44 | +0.2 | **weak** |

Summary (all groups): followed 18, weak 12, ignored 2, rare 0, indirect 0, dropped 11

