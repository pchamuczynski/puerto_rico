# League: 80 games, reference v29

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v34 | 80 | 29.8 +-4.9 | 35.86 | 80 | +5.6 +-7.7 | +0.7 | +0.96 +-0.86 |
| v33 | 80 | 25.4 +-4.8 | 35.98 | 80 | +1.2 +-7.6 | +0.2 | +1.07 +-0.81 |
| v29 | 80 | 24.2 +-4.4 | 34.90 | | | | |
| v30 | 80 | 20.6 +-4.3 | 35.09 | 80 | -3.5 +-6.9 | -0.5 | +0.19 +-0.73 |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v34 | 40 | 30.8 +-7.1 | 35.15 | 20 | +15.0 +-10.9 | +1.4 | +1.50 +-1.12 |
| v29 | 40 | 23.3 +-6.4 | 33.83 | | | | |
| v33 | 40 | 22.5 +-6.4 | 36.15 | | | | |
| v30 | 40 | 21.2 +-6.2 | 35.40 | 20 | -30.0 +-12.8 | -2.3 | +0.20 +-1.90 |

## Seats that start with corn

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v34 | 40 | 28.7 +-6.9 | 36.58 | 20 | +2.5 +-12.3 | +0.2 | -0.20 +-1.96 |
| v33 | 40 | 28.3 +-7.1 | 35.80 | | | | |
| v29 | 40 | 25.0 +-6.2 | 35.98 | | | | |
| v30 | 40 | 20.0 +-6.1 | 34.77 | 20 | -20.0 +-12.2 | -1.6 | -0.95 +-1.19 |
# Rule check: v30 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v30 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.30 | 0.31 | -0.2 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.06 | 0.05 | -0.3 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v30 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.82 | 0.80 | +0.3 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.65 | 0.33 | -2.4 | **ignored** |
| middle | build Large Indigo Plant | bias +0.3 | 0.53 | 0.45 | +0.7 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.05 | +0.6 | **dropped** |
| middle | build Hospice | bias +0.3 | 0.25 | 0.28 | -0.3 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v30 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.35 | 0.35 | +0.0 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.10 | 0.05 | -0.8 | **dropped** |

Summary (all groups): followed 0, weak 0, ignored 1, rare 0, indirect 0, dropped 8

# Rule check: v33 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v33 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias -0.7 | 0.07 | 0.31 | +4.0 | **followed** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.05 | +0.8 | **dropped** |
| final | build Hospice | bias -1 | 0.04 | 0.29 | +4.5 | **followed** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v33 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.85 | 0.80 | +0.6 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.33 | 0.33 | -0.0 | **ignored** |
| middle | build Hospice | bias -0.7 | 0.07 | 0.28 | +2.4 | **followed** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.05 | +0.6 | **dropped** |
| middle | build Large Indigo Plant | bias +0.3 | 0.47 | 0.45 | +0.2 | **dropped** |
| final | build Hospice | bias -1 | 0.03 | 0.30 | +3.5 | **followed** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v33 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias -0.7 | 0.07 | 0.35 | +3.2 | **followed** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.05 | +0.6 | **dropped** |
| final | build Hospice | bias -1 | 0.05 | 0.28 | +2.8 | **followed** |

Summary (all groups): followed 6, weak 0, ignored 1, rare 0, indirect 0, dropped 5

# Rule check: v34 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v34 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.29 | 0.23 | +0.9 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.01 | 0.03 | +0.6 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v34 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.90 | 0.80 | +1.2 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.40 | 0.33 | -0.6 | **ignored** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.03 | +1.0 | **dropped** |
| middle | build Large Indigo Plant | bias +0.3 | 0.53 | 0.45 | +0.7 | **dropped** |
| middle | build Hospice | bias +0.3 | 0.25 | 0.25 | +0.0 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v34 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.33 | 0.20 | +1.3 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.03 | -0.0 | **dropped** |

Summary (all groups): followed 0, weak 0, ignored 1, rare 0, indirect 0, dropped 8

