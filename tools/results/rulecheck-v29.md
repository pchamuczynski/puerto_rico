# Rule check: v29 against v16, 500 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.39 | 0.31 | -3.6 | **dropped** |
| middle | build Factory | bias +1 | 0.10 | 0.05 | +5.0 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.84 | 0.99 | +4.0 | **followed** |
| middle | take Trader | bias -0.2 | 1.21 | 1.18 | -0.5 | **dropped** |
| final | take Prospector | bias -0.3 | 0.17 | 0.45 | +12.4 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.13 | +11.9 | **followed** |
| final | take Craftsman | bias -0.3 | 0.20 | 0.44 | +10.4 | **followed** |
| final | build Large Market | bias -0.8 | 0.01 | 0.10 | +8.8 | **followed** |
| final | take Captain | bias +0.6 | 0.76 | 0.49 | +8.8 | **followed** |
| final | take Builder | bias +0.3 | 0.63 | 0.42 | +7.3 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.09 | 0.20 | +6.8 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.21 | 0.33 | +5.7 | **followed** |
| final | build Tobacco Storage | bias +0.3 | 0.10 | 0.10 | +0.3 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias +0.2 | 0.65 | 0.58 | +1.6 | **dropped** |
| opening | take Trader | bias -0.2 | 0.39 | 0.32 | -2.2 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.81 | 1.02 | +3.9 | **followed** |
| middle | build Factory | bias +1 | 0.11 | 0.05 | +3.4 | **followed** |
| middle | take Trader | bias -0.2 | 1.19 | 1.18 | -0.1 | **dropped** |
| final | take Prospector | bias -0.3 | 0.17 | 0.45 | +8.8 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +8.7 | **followed** |
| final | build Large Market | bias -0.8 | 0.00 | 0.09 | +6.7 | **followed** |
| final | take Captain | bias +0.6 | 0.71 | 0.47 | +5.7 | **followed** |
| final | take Craftsman | bias -0.3 | 0.19 | 0.37 | +5.6 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.18 | +4.7 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.33 | +4.4 | **followed** |
| final | take Builder | bias +0.3 | 0.65 | 0.47 | +4.3 | **followed** |
| final | build Tobacco Storage | bias +0.3 | 0.09 | 0.10 | -0.6 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v29 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.93 | +80.2 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.90 | 2.29 | +10.7 | **followed** |
| opening | take Mayor | bias -0.2 | 0.60 | 0.60 | -0.2 | **dropped** |
| opening | take Trader | bias -0.2 | 0.39 | 0.30 | -2.9 | **dropped** |
| middle | build Factory | bias +1 | 0.10 | 0.04 | +3.7 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.87 | 0.96 | +1.8 | **weak** |
| middle | take Trader | bias -0.2 | 1.22 | 1.18 | -0.6 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.20 | 0.51 | +9.1 | **followed** |
| final | take Prospector | bias -0.3 | 0.17 | 0.45 | +8.8 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +8.1 | **followed** |
| final | take Captain | bias +0.6 | 0.80 | 0.51 | +6.7 | **followed** |
| final | take Builder | bias +0.3 | 0.60 | 0.37 | +6.1 | **followed** |
| final | build Large Market | bias -0.8 | 0.02 | 0.12 | +6.0 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.10 | 0.21 | +4.9 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.22 | 0.33 | +3.8 | **followed** |
| final | build Tobacco Storage | bias +0.3 | 0.11 | 0.09 | +1.1 | **dropped** |

Summary (all groups): followed 31, weak 1, ignored 0, rare 0, indirect 0, dropped 11
