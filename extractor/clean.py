import numpy as np
import pandas as pd


def countries_frame(rows):
    df = pd.DataFrame(rows).drop_duplicates(subset="country").dropna(subset=["population", "area_km2"])
    df = df[df["area_km2"] > 0].copy()
    df["density_per_km2"] = np.round(df["population"] / df["area_km2"], 2)
    return df.sort_values("density_per_km2", ascending=False).reset_index(drop=True)


def hockey_frame(rows):
    df = pd.DataFrame(rows).drop_duplicates(subset=["team", "year"]).copy()
    df["goal_diff"] = df["goals_for"] - df["goals_against"]
    df["win_pct"] = np.round(df["wins"] / (df["wins"] + df["losses"]), 3)
    return df.reset_index(drop=True)
