# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 100 | 27.2 +-4.3 | 34.62 | 50 | +4.3 +-7.0 | +0.6 | +1.38 +-0.70 |
| v16 | 100 | 22.8 +-4.2 | 33.24 | | | | |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 50 | 26.7 +-6.1 | 34.32 | 50 | +1.7 +-10.0 | +0.2 | +2.04 +-1.16 |
| v16 | 50 | 25.0 +-6.1 | 32.28 | | | | |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v29 | 50 | 27.7 +-6.2 | 34.92 | 50 | +7.0 +-9.7 | +0.7 | +0.72 +-0.81 |
| v16 | 50 | 20.7 +-5.7 | 34.20 | | | | |
# Rule check: v29 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.33 | 0.36 | +0.4 | **dropped** |
| middle | build Factory | bias +1 | 0.14 | 0.04 | +2.5 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.92 | 1.13 | +1.6 | **weak** |
| middle | take Trader | bias -0.2 | 0.98 | 1.19 | +1.5 | **dropped** |
| final | take Prospector | bias -0.3 | 0.18 | 0.44 | +3.8 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.10 | +3.3 | **followed** |
| final | take Captain | bias +0.6 | 0.75 | 0.50 | +2.6 | **followed** |
| final | take Craftsman | bias -0.3 | 0.27 | 0.42 | +2.1 | **followed** |
| final | build Large Market | bias -0.8 | 0.01 | 0.06 | +1.9 | **weak** |
| final | take Builder | bias +0.3 | 0.60 | 0.44 | +1.8 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.17 | 0.28 | +1.8 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.10 | 0.18 | +1.6 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.06 | 0.07 | -0.3 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias +0.2 | 0.86 | 0.42 | +2.8 | **dropped** |
| opening | take Trader | bias -0.2 | 0.24 | 0.28 | +0.4 | **dropped** |
| middle | build Factory | bias +1 | 0.18 | 0.04 | +2.3 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.86 | 1.18 | +1.8 | **weak** |
| middle | take Trader | bias -0.2 | 1.00 | 1.26 | +1.4 | **dropped** |
| final | take Prospector | bias -0.3 | 0.16 | 0.52 | +3.7 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +2.8 | **followed** |
| final | take Builder | bias +0.3 | 0.72 | 0.42 | +2.2 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.24 | +0.4 | **weak** |
| final | take Captain | bias +0.6 | 0.58 | 0.54 | +0.3 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.12 | 0.12 | -0.0 | **ignored** |
| final | build Large Market | bias -0.8 | 0.00 | 0.00 | +0.0 | **rare** |
| final | build Tobacco Storage | bias +0.3 | 0.06 | 0.06 | +0.0 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.34 | 0.34 | -0.0 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.92 | +23.7 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.86 | 2.38 | +4.1 | **followed** |
| opening | take Mayor | bias -0.2 | 0.46 | 0.54 | +0.6 | **dropped** |
| opening | take Trader | bias -0.2 | 0.42 | 0.44 | +0.2 | **dropped** |
| middle | build Factory | bias +1 | 0.10 | 0.04 | +1.2 | **weak** |
| middle | take Trader | bias -0.2 | 0.96 | 1.12 | +0.8 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.98 | 1.08 | +0.5 | **weak** |
| final | take Captain | bias +0.6 | 0.92 | 0.46 | +3.4 | **followed** |
| final | take Craftsman | bias -0.3 | 0.20 | 0.50 | +3.0 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.24 | +2.2 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.14 | 0.32 | +2.2 | **followed** |
| final | build Large Market | bias -0.8 | 0.02 | 0.12 | +2.0 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.06 | +1.8 | **weak** |
| final | take Prospector | bias -0.3 | 0.20 | 0.36 | +1.6 | **weak** |
| final | take Builder | bias +0.3 | 0.48 | 0.46 | +0.2 | **weak** |
| final | build Tobacco Storage | bias +0.3 | 0.06 | 0.08 | -0.4 | **dropped** |

Summary (all groups): followed 15, weak 14, ignored 2, rare 1, indirect 0, dropped 11

