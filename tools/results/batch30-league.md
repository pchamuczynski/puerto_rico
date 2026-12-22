# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v16 | 50 | 31.7 +-6.3 | 34.78 | | | | |
| v28 | 50 | 30.7 +-6.5 | 34.18 | 50 | -1.0 +-11.0 | -0.1 | -0.60 +-1.01 |
| v25 | 50 | 20.0 +-5.5 | 33.20 | 50 | -11.7 +-9.7 | -1.2 | -1.58 +-1.05 |
| v27 | 50 | 17.7 +-5.1 | 33.42 | 50 | -14.0 +-9.2 | -1.5 | -1.36 +-0.99 |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v28 | 26 | 28.2 +-8.8 | 35.15 | 13 | +15.4 +-19.1 | +0.8 | +0.85 +-2.46 |
| v27 | 25 | 22.0 +-8.2 | 31.28 | | | | |
| v16 | 25 | 21.3 +-7.6 | 35.20 | | | | |
| v25 | 24 | 18.8 +-7.9 | 30.79 | 12 | +4.2 +-19.9 | +0.2 | +0.25 +-1.51 |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v16 | 25 | 42.0 +-9.9 | 34.36 | | | | |
| v28 | 24 | 33.3 +-9.8 | 33.12 | 12 | -4.2 +-21.7 | -0.2 | -1.08 +-1.53 |
| v25 | 26 | 21.2 +-7.9 | 35.42 | 13 | -38.5 +-21.3 | -1.8 | -3.85 +-1.18 |
| v27 | 25 | 13.3 +-6.0 | 35.56 | | | | |
# Rule check: v25 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | plant Sugar | bias -0.5 | 0.72 | 1.30 | +3.1 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.08 | 0.22 | +2.0 | **weak** |
| middle | build Factory | bias +1 | 0.08 | 0.02 | +1.4 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.20 | 0.32 | +1.4 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.06 | +1.8 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.14 | 0.16 | +0.3 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.26 | 0.24 | -0.2 | **ignored** |
| final | build Tobacco Storage | bias -0.7 | 0.10 | 0.06 | -0.7 | **ignored** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | plant Sugar | bias -0.5 | 0.83 | 1.36 | +1.9 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.25 | 0.48 | +1.7 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.04 | 0.12 | +1.0 | **weak** |
| middle | build Factory | bias +1 | 0.08 | 0.04 | +0.6 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.08 | +1.4 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.04 | 0.08 | +0.6 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.25 | 0.28 | +0.2 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.17 | 0.16 | -0.1 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.68 | +7.1 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.62 | 2.20 | +3.1 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.62 | 1.24 | +2.3 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.12 | 0.32 | +1.8 | **weak** |
| middle | build Factory | bias +1 | 0.08 | 0.00 | +1.4 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.15 | 0.16 | +0.1 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.04 | +1.0 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.12 | 0.16 | +0.5 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.27 | 0.20 | -0.6 | **ignored** |
| final | build Tobacco Storage | bias -0.7 | 0.15 | 0.04 | -1.4 | **ignored** |

Summary (all groups): followed 4, weak 17, ignored 5, rare 0, indirect 0, dropped 0

# Rule check: v27 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v27 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.46 | 0.36 | -0.8 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.70 | 1.30 | +3.4 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.14 | 0.32 | +2.2 | **followed** |
| middle | build Factory | bias +1 | 0.10 | 0.02 | +1.7 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.10 | 0.22 | +1.6 | **weak** |
| middle | take Trader | bias -0.2 | 1.06 | 1.40 | +1.6 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.16 | 0.68 | +4.9 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.22 | +3.7 | **followed** |
| final | take Builder | bias +0.3 | 0.64 | 0.32 | +2.5 | **followed** |
| final | take Prospector | bias -0.3 | 0.20 | 0.44 | +2.4 | **followed** |
| final | take Captain | bias +0.6 | 0.68 | 0.46 | +1.8 | **weak** |
| final | build Large Market | bias -0.8 | 0.02 | 0.06 | +1.0 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.10 | 0.16 | +0.9 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.24 | +0.5 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.06 | 0.06 | -0.0 | **ignored** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v27 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias +0.2 | 0.40 | 0.40 | +0.0 | **dropped** |
| opening | take Trader | bias -0.2 | 0.44 | 0.24 | -1.1 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.76 | 1.36 | +2.5 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.20 | 0.48 | +2.1 | **followed** |
| middle | take Trader | bias -0.2 | 0.96 | 1.36 | +1.5 | **dropped** |
| middle | build Factory | bias +1 | 0.04 | 0.04 | +0.0 | **ignored** |
| middle | build Small Sugar Mill | bias -1 | 0.12 | 0.12 | -0.0 | **ignored** |
| final | take Craftsman | bias -0.3 | 0.20 | 0.60 | +3.1 | **followed** |
| final | take Prospector | bias -0.3 | 0.16 | 0.48 | +2.1 | **followed** |
| final | take Builder | bias +0.3 | 0.64 | 0.24 | +2.0 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.28 | +0.7 | **weak** |
| final | build Large Market | bias -0.8 | 0.04 | 0.08 | +0.6 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.04 | 0.08 | +0.6 | **weak** |
| final | take Captain | bias +0.6 | 0.56 | 0.48 | +0.5 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.16 | 0.16 | -0.0 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v27 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.68 | +7.1 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.84 | 2.20 | +2.3 | **followed** |
| opening | take Trader | bias -0.2 | 0.48 | 0.48 | -0.0 | **dropped** |
| opening | take Mayor | bias -0.2 | 0.88 | 0.60 | -1.6 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.64 | 1.24 | +2.3 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.08 | 0.32 | +2.2 | **followed** |
| middle | build Factory | bias +1 | 0.16 | 0.00 | +2.1 | **followed** |
| middle | take Trader | bias -0.2 | 1.16 | 1.44 | +0.9 | **dropped** |
| middle | build Large Sugar Mill | bias -2.5 | 0.08 | 0.16 | +0.9 | **weak** |
| final | take Craftsman | bias -0.3 | 0.12 | 0.76 | +3.8 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.32 | +3.4 | **followed** |
| final | take Captain | bias +0.6 | 0.80 | 0.44 | +2.1 | **followed** |
| final | take Builder | bias +0.3 | 0.64 | 0.40 | +1.5 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.16 | +1.4 | **weak** |
| final | take Prospector | bias -0.3 | 0.24 | 0.40 | +1.2 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.04 | +1.0 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.20 | -0.0 | **ignored** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.04 | -0.6 | **ignored** |

Summary (all groups): followed 18, weak 17, ignored 6, rare 0, indirect 0, dropped 8

# Rule check: v28 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v28 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.38 | 0.36 | -0.2 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.92 | 1.30 | +2.2 | **followed** |
| middle | take Trader | bias -0.2 | 1.10 | 1.40 | +1.4 | **dropped** |
| middle | build Factory | bias +1 | 0.06 | 0.02 | +1.0 | **weak** |
| final | take Craftsman | bias -0.3 | 0.12 | 0.68 | +5.2 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.22 | +3.7 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.02 | 0.16 | +2.5 | **followed** |
| final | take Builder | bias +0.3 | 0.60 | 0.32 | +2.4 | **followed** |
| final | take Captain | bias +0.6 | 0.76 | 0.46 | +2.3 | **followed** |
| final | take Prospector | bias -0.3 | 0.22 | 0.44 | +2.2 | **followed** |
| final | build Large Market | bias -0.8 | 0.00 | 0.06 | +1.8 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.22 | 0.24 | +0.2 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.12 | 0.06 | -1.0 | **ignored** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v28 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias +0.2 | 0.50 | 0.40 | +0.5 | **dropped** |
| opening | take Trader | bias -0.2 | 0.50 | 0.24 | -1.7 | **dropped** |
| middle | plant Sugar | bias -0.5 | 1.00 | 1.36 | +1.6 | **weak** |
| middle | take Trader | bias -0.2 | 1.08 | 1.36 | +1.1 | **dropped** |
| middle | build Factory | bias +1 | 0.12 | 0.04 | +1.0 | **weak** |
| final | take Craftsman | bias -0.3 | 0.12 | 0.60 | +4.1 | **followed** |
| final | take Builder | bias +0.3 | 0.62 | 0.24 | +2.3 | **followed** |
| final | take Prospector | bias -0.3 | 0.15 | 0.48 | +2.2 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.00 | 0.16 | +2.1 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | take Captain | bias +0.6 | 0.81 | 0.48 | +1.7 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.08 | +1.4 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.19 | 0.28 | +0.7 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.15 | 0.08 | -0.8 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v28 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.68 | +7.1 | **followed** |
| opening | take Trader | bias -0.2 | 0.25 | 0.48 | +1.6 | **dropped** |
| opening | build a production building | production weight 1 -> 0.5 | 1.96 | 2.20 | +1.3 | **weak** |
| opening | take Mayor | bias -0.2 | 0.54 | 0.60 | +0.3 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.83 | 1.24 | +1.5 | **weak** |
| middle | take Trader | bias -0.2 | 1.12 | 1.44 | +1.0 | **dropped** |
| middle | build Factory | bias +1 | 0.00 | 0.00 | +0.0 | **rare** |
| final | take Craftsman | bias -0.3 | 0.12 | 0.76 | +3.5 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.32 | +3.4 | **followed** |
| final | take Captain | bias +0.6 | 0.71 | 0.44 | +1.5 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.16 | +1.4 | **weak** |
| final | take Builder | bias +0.3 | 0.58 | 0.40 | +1.1 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.04 | +1.0 | **weak** |
| final | take Prospector | bias -0.3 | 0.29 | 0.40 | +0.8 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.25 | 0.20 | -0.4 | **ignored** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.04 | -0.6 | **ignored** |

Summary (all groups): followed 14, weak 16, ignored 4, rare 1, indirect 0, dropped 8

