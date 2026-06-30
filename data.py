import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('premier-league-matches.csv')

df['result'] = df['FTR'].map({'H': 'Home Win', 'A': 'Away Win', 'D': 'Draw'})

print(df['result'].value_counts())
print(df['result'].value_counts(normalize=True).round(3))