# League: 80 games, reference v29

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v30 | 80 | 33.5 +-5.2 | 33.95 | 80 | +6.7 +-8.4 | +0.8 | -1.11 +-0.77 |
| v32 | 80 | 28.5 +-4.9 | 33.79 | 80 | +1.7 +-8.1 | +0.2 | -1.27 +-0.81 |
| v29 | 80 | 26.9 +-4.8 | 35.06 | | | | |
| v31 | 80 | 11.0 +-3.3 | 32.84 | 80 | -15.8 +-6.4 | -2.5 | -2.23 +-0.67 |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v29 | 40 | 30.0 +-6.9 | 33.77 | | | | |
| v30 | 40 | 23.8 +-6.7 | 33.75 | 20 | -12.5 +-14.5 | -0.9 | -3.30 +-1.72 |
| v32 | 40 | 18.3 +-5.8 | 32.55 | 20 | -5.8 +-15.6 | -0.4 | -0.85 +-1.49 |
| v31 | 40 | 12.5 +-5.0 | 33.33 | | | | |

## Seats that start with corn

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v30 | 40 | 43.3 +-7.6 | 34.15 | 20 | +30.0 +-19.3 | +1.6 | +0.90 +-1.62 |
| v32 | 40 | 38.8 +-7.7 | 35.02 | 20 | +7.5 +-16.3 | +0.5 | -2.10 +-1.49 |
| v29 | 40 | 23.8 +-6.7 | 36.35 | | | | |
| v31 | 40 | 9.6 +-4.4 | 32.35 | | | | |
# Rule check: v30 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v30 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.38 | 0.23 | +2.1 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.07 | 0.07 | -0.0 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v30 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.82 | 0.75 | +0.8 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.40 | 0.50 | +0.8 | **weak** |
| middle | build Hospice | bias +0.3 | 0.40 | 0.20 | +2.0 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.07 | 0.10 | +0.4 | **dropped** |
| middle | build Large Indigo Plant | bias +0.3 | 0.25 | 0.42 | -1.7 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v30 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.35 | 0.25 | +1.0 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.07 | 0.05 | -0.5 | **dropped** |

Summary (all groups): followed 0, weak 1, ignored 0, rare 0, indirect 0, dropped 8

# Rule check: v31 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v31 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +1.5 | 0.38 | 0.23 | +2.1 | **followed** |
| middle | build Wharf | bias -0.6 | 0.06 | 0.07 | +0.3 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v31 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.85 | 0.75 | +1.1 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.45 | 0.50 | +0.4 | **weak** |
| middle | build Hospice | bias +1.5 | 0.40 | 0.20 | +2.0 | **weak** |
| middle | build Large Indigo Plant | bias +0.3 | 0.57 | 0.42 | +1.3 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.05 | 0.10 | +0.8 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v31 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +1.5 | 0.35 | 0.25 | +1.0 | **weak** |
| middle | build Wharf | bias -0.6 | 0.07 | 0.05 | -0.5 | **dropped** |

Summary (all groups): followed 1, weak 3, ignored 0, rare 0, indirect 0, dropped 5

# Rule check: v32 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v32 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.33 | 0.23 | +1.4 | **dropped** |
| middle | take Captain | shipping weight 1 -> 1.25 | 1.60 | 1.43 | +1.0 | **weak** |
| middle | build Wharf | bias +0.4 | 0.04 | 0.07 | -1.0 | **ignored** |
| middle | build Harbor | bias +1 | 0.01 | 0.09 | -2.2 | **ignored** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v32 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.93 | 0.75 | +2.2 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.33 | 0.50 | +1.4 | **weak** |
| middle | build Large Indigo Plant | bias +0.3 | 0.55 | 0.42 | +1.1 | **dropped** |
| middle | build Hospice | bias +0.3 | 0.28 | 0.20 | +0.8 | **dropped** |
| middle | take Captain | shipping weight 1 -> 1.25 | 1.57 | 1.40 | +0.7 | **weak** |
| middle | build Wharf | bias +0.4 | 0.05 | 0.10 | -0.8 | **ignored** |
| middle | build Harbor | bias +1 | 0.00 | 0.10 | -2.1 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v32 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.38 | 0.25 | +1.2 | **dropped** |
| middle | take Captain | shipping weight 1 -> 1.25 | 1.62 | 1.45 | +0.7 | **weak** |
| middle | build Wharf | bias +0.4 | 0.03 | 0.05 | -0.6 | **ignored** |
| middle | build Harbor | bias +1 | 0.03 | 0.07 | -1.0 | **ignored** |

Summary (all groups): followed 0, weak 4, ignored 6, rare 0, indirect 0, dropped 5

