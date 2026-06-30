# PL Match Prediction

Predicting Premier League match outcomes (Home Win / Away Win / Draw) using logistic regression based on rolling average form features.

## Overview

Uses historical Premier League match data from 1992–2022 and engineers pre-match features from each team's recent form:

- **Goals scored** (home/away rolling 5-match average)
- **Goals conceded** (home/away rolling 5-match average)

A logistic regression model is trained on these features to predict the full-time result (`FTR`).

## Getting Started

```bash
uv sync
uv run python model.py
```

## Dependencies

- Python >= 3.11
- pandas, matplotlib, scikit-learn, seaborn

Managed with `uv`.
