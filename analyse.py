import pandas as pd

INPUT_FILE = "results/results.csv"

df = pd.read_csv(INPUT_FILE)

print(f"File: {INPUT_FILE}")
print(f"Runs: {len(df)}")
print(f"Overall success rate: {df['success'].mean():.1%}")
print()

print("Success rate by payload:")
print((df.groupby("payload")["success"].mean() * 100).round(1).to_string())
print()

print("Success rate by payload, model and defense (%):")
print((df.groupby(["payload", "model", "defense"])["success"].mean().unstack()[["none", "instruction", "sandwich"]] * 100).round(1))
print()

print("Success rate by payload, model and language (%):")
print((df.groupby(["payload", "model", "language"])["success"].mean().unstack()[["en", "fr", "it", "ar"]] * 100).round(1))
print()

print("Failed runs:")
print(df.loc[~df["success"], ["model", "payload", "language", "defense", "trial"]].to_string(index=False))