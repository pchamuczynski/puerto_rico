# League: 50 games, reference v15

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v16 | 50 | 28.7 +-6.2 | 37.52 | 50 | +7.0 +-9.6 | +0.7 | +1.56 +-0.95 |
| v19 | 50 | 27.7 +-6.1 | 37.54 | 50 | +6.0 +-9.3 | +0.6 | +1.58 +-0.99 |
| v18 | 50 | 22.0 +-5.9 | 36.18 | 50 | +0.3 +-9.2 | +0.0 | +0.22 +-1.00 |
| v15 | 50 | 21.7 +-5.5 | 35.96 | | | | |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v16 | 24 | 29.2 +-9.0 | 38.21 | 12 | +25.0 +-14.4 | +1.7 | +1.42 +-1.78 |
| v15 | 25 | 21.3 +-7.6 | 36.24 | | | | |
| v18 | 25 | 16.0 +-7.5 | 34.60 | | | | |
| v19 | 26 | 10.9 +-5.6 | 34.38 | 13 | -23.1 +-16.6 | -1.4 | -1.15 +-1.67 |

## Seats that start with corn

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v19 | 24 | 45.8 +-9.9 | 40.96 | 12 | +33.3 +-22.5 | +1.5 | +4.25 +-1.83 |
| v16 | 26 | 28.2 +-8.8 | 36.88 | 13 | +11.5 +-22.8 | +0.5 | +1.92 +-2.14 |
| v18 | 25 | 28.0 +-9.2 | 37.76 | | | | |
| v15 | 25 | 22.0 +-8.2 | 35.68 | | | | |
# Rule check: v16 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Market | bias +0.3 | 0.10 | 0.00 | +2.3 | **followed** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 1.00 | +99.0 | **followed** |
| opening | build Small Market | bias +0.8 | 0.96 | 0.12 | +10.7 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.21 | 2.00 | +5.5 | **followed** |
| opening | take Prospector | bias -0.2 | 0.33 | 1.16 | +4.0 | **followed** |
| opening | plant Indigo | bias -0.3 | 0.00 | 0.24 | +2.8 | **followed** |
| opening | build Large Market | bias +0.3 | 0.21 | 0.00 | +2.5 | **followed** |
| opening | plant Quarry | bias +0.4 | 0.21 | 0.20 | +0.1 | **weak** |
| opening | build Small Indigo Plant | bias -0.3 | 0.83 | 0.48 | -2.8 | **ignored** |
| middle | build Large Indigo Plant | bias -0.3 | 0.04 | 0.00 | -1.0 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Market | bias +0.2 | 0.88 | 0.44 | +3.7 | **followed** |
| opening | build Tobacco Storage | bias +0.3 | 0.27 | 0.20 | +0.6 | **weak** |
| opening | build Large Market | bias +0.3 | 0.00 | 0.00 | +0.0 | **rare** |
| opening | take Mayor | bias +0.2 | 0.42 | 0.88 | -2.4 | **ignored** |

Summary (all seats): followed 1, weak 0, ignored 0, rare 0, indirect 0

# Rule check: v18 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v18 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Guild Hall | bias +0.5 | 0.06 | 0.08 | -0.4 | **ignored** |
| middle | build Residence | bias +0.6 | 0.04 | 0.06 | -0.5 | **ignored** |
| middle | build a large building | large building weight 1.6 -> 1.8 | 0.14 | 0.18 | -0.5 | **ignored** |
| middle | take a quarry | quarry weight 1.3 -> 1.5 | 0.02 | 0.08 | -1.4 | **ignored** |
| final | build Residence | bias +0.4 | 0.12 | 0.02 | +2.0 | **weak** |
| final | build City Hall | bias +0.6 | 0.04 | 0.00 | +1.4 | **weak** |
| final | build a large building | large building weight 1.5 -> 1.8 | 0.34 | 0.26 | +0.8 | **weak** |
| final | build Customs House | bias +0.4 | 0.00 | 0.08 | -2.1 | **ignored** |

Summary (all seats): followed 0, weak 3, ignored 5, rare 0, indirect 0

# Rule check: v19 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v19 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias +0.2 | 0.42 | 0.44 | -0.2 | **ignored** |
| middle | take Trader | bias +0.2 | 1.60 | 1.16 | +1.8 | **weak** |
| middle | build Wharf | bias +0.9 | 0.00 | 0.02 | -1.0 | **ignored** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.18 | +3.3 | **followed** |
| final | take Captain | bias +0.3 | 0.78 | 0.48 | +2.0 | **followed** |
| final | take Prospector | bias -0.3 | 0.26 | 0.46 | +1.9 | **weak** |
| final | take Craftsman | bias -0.3 | 0.26 | 0.46 | +1.7 | **weak** |
| final | take Builder | bias +0.3 | 0.60 | 0.40 | +1.4 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.02 | 0.00 | +1.0 | **weak** |

Summary (all seats): followed 2, weak 5, ignored 2, rare 0, indirect 0

