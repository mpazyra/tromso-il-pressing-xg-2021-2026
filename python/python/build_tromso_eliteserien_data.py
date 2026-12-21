"""
Eliteserien (2021-2026) - Tromso IL pressing, xG, and season scale builder.

Note: Pipeline structure drafted with AI assistance and manually verified
for data hygiene, edge cases, and metric scaling. Non-commercial portfolio
project using FotMob reference data.
"""

from __future__ import annotations

import os
from pathlib import Path
import numpy as np
import pandas as pd

DEFAULT_OUTPUT_DIR = Path(os.getenv("TROMSO_OUTPUT_DIR", "data/processed"))

# Raw season data extracted from FotMob screenshots (2021-2026)
# Format: (season, xg_rank, team_name, xg, goals, xg_conceded)
RAW_SEASON_DATA: list[tuple[int, int, str, float, int, float]] = [
    # 2026
    (2026, 1, "Bodø/Glimt", 86.7, 78, 30.1),
    (2026, 2, "Viking", 72.7, 86, 38.5),
    (2026, 3, "Molde", 68.6, 72, 48.6),
    (2026, 4, "Rosenborg", 63.6, 65, 44.0),
    (2026, 5, "Vålerenga", 56.7, 49, 61.6),
    (2026, 6, "Brann", 56.2, 55, 57.0),
    (2026, 7, "Tromsø", 53.0, 56, 41.8),
    (2026, 8, "Sarpsborg 08", 52.4, 36, 51.7),
    (2026, 9, "Lillestrøm", 48.9, 43, 52.7),
    (2026, 10, "Aalesund", 48.1, 53, 73.2),
    (2026, 11, "Hamarkameratene", 45.9, 41, 59.0),
    (2026, 12, "Sandefjord", 45.4, 41, 57.6),
    (2026, 13, "Start", 42.0, 32, 62.1),
    (2026, 14, "Kristiansund", 41.4, 39, 60.9),
    (2026, 15, "Fredrikstad", 39.6, 38, 58.3),
    (2026, 16, "KFUM", 39.1, 39, 63.5),
    # 2025
    (2025, 1, "Bodø/Glimt", 74.2, 85, 33.2),
    (2025, 2, "Brann", 59.8, 55, 32.8),
    (2025, 3, "Viking", 58.5, 77, 34.6),
    (2025, 4, "Sarpsborg 08", 56.6, 48, 49.4),
    (2025, 5, "Tromsø", 51.9, 50, 31.6),
    (2025, 6, "Molde", 47.4, 46, 41.5),
    (2025, 7, "Rosenborg", 45.4, 45, 43.4),
    (2025, 8, "Vålerenga", 44.3, 49, 49.2),
    (2025, 9, "Sandefjord", 42.8, 55, 47.2),
    (2025, 10, "KFUM", 40.6, 42, 33.1),
    (2025, 11, "Bryne", 39.6, 37, 47.1),
    (2025, 12, "Fredrikstad", 39.3, 38, 43.4),
    (2025, 13, "Kristiansund", 39.0, 37, 59.7),
    (2025, 14, "Hamarkameratene", 38.4, 42, 52.2),
    (2025, 15, "Strømsgodset", 36.4, 37, 63.6),
    (2025, 16, "FK Haugesund", 26.2, 22, 78.5),
    # 2024
    (2024, 1, "Brann", 57.1, 55, 39.5),
    (2024, 2, "Molde", 57.0, 64, 34.2),
    (2024, 3, "Bodø/Glimt", 54.8, 71, 31.1),
    (2024, 4, "Rosenborg", 54.5, 52, 38.1),
    (2024, 5, "Viking", 48.8, 61, 37.6),
    (2024, 6, "Strømsgodset", 44.0, 32, 52.0),
    (2024, 7, "Sarpsborg 08", 43.9, 43, 51.3),
    (2024, 8, "Sandefjord", 41.6, 41, 44.2),
    (2024, 9, "Tromsø", 40.7, 34, 48.7),
    (2024, 10, "Fredrikstad", 39.3, 39, 38.1),
    (2024, 11, "Lillestrøm", 39.0, 33, 49.0),
    (2024, 12, "Kristiansund", 37.3, 32, 50.2),
    (2024, 13, "FK Haugesund", 36.8, 29, 51.5),
    (2024, 14, "KFUM", 34.4, 35, 29.7),
    (2024, 15, "Hamarkameratene", 33.2, 34, 45.2),
    (2024, 16, "Odds Ballklubb", 29.4, 26, 51.2),
    # 2023
    (2023, 1, "Bodø/Glimt", 68.2, 78, 33.1),
    (2023, 2, "Molde", 60.0, 65, 36.4),
    (2023, 3, "Viking", 58.3, 61, 44.7),
    (2023, 4, "Brann", 53.1, 55, 37.3),
    (2023, 5, "Lillestrøm", 49.3, 49, 40.9),
    (2023, 6, "Sarpsborg 08", 48.7, 55, 42.6),
    (2023, 7, "Rosenborg", 45.0, 46, 51.1),
    (2023, 8, "Tromsø", 40.9, 48, 33.0),
    (2023, 9, "Vålerenga", 40.1, 39, 41.7),
    (2023, 10, "Strømsgodset", 39.3, 37, 42.2),
    (2023, 11, "Sandefjord", 37.8, 47, 58.5),
    (2023, 12, "Odds Ballklubb", 36.8, 42, 46.9),
    (2023, 13, "Hamarkameratene", 36.8, 39, 51.7),
    (2023, 14, "Stabæk", 34.1, 30, 47.3),
    (2023, 15, "Aalesund", 33.3, 23, 56.2),
    (2023, 16, "FK Haugesund", 28.6, 34, 46.8),
    # 2022
    (2022, 1, "Bodø/Glimt", 64.0, 86, 29.0),
    (2022, 2, "Molde", 58.8, 71, 29.2),
    (2022, 3, "Rosenborg", 49.3, 69, 32.0),
    (2022, 4, "Viking", 46.8, 48, 32.6),
    (2022, 5, "Sarpsborg 08", 44.8, 57, 39.9),
    (2022, 6, "Vålerenga", 44.8, 52, 39.2),
    (2022, 7, "Odds Ballklubb", 43.1, 43, 42.2),
    (2022, 8, "Kristiansund", 38.2, 37, 46.3),
    (2022, 9, "FK Haugesund", 37.1, 42, 41.6),
    (2022, 10, "Lillestrøm", 35.7, 49, 34.2),
    (2022, 11, "Tromsø", 35.0, 46, 32.0),
    (2022, 12, "Strømsgodset", 33.2, 44, 52.6),
    (2022, 13, "Sandefjord", 32.0, 42, 54.6),
    (2022, 14, "Aalesund", 28.7, 32, 39.1),
    (2022, 15, "Hamarkameratene", 26.5, 33, 38.0),
    (2022, 16, "Jerv", 24.3, 30, 59.9),
    # 2021
    (2021, 1, "Molde", 61.7, 70, 40.9),
    (2021, 2, "Bodø/Glimt", 55.5, 59, 33.5),
    (2021, 3, "Viking", 54.4, 60, 46.2),
    (2021, 4, "Lillestrøm", 50.2, 49, 37.9),
    (2021, 5, "Vålerenga", 47.8, 46, 42.2),
    (2021, 6, "Kristiansund", 46.9, 41, 53.0),
    (2021, 7, "Brann", 46.5, 38, 43.7),
    (2021, 8, "Strømsgodset", 45.5, 43, 51.3),
    (2021, 9, "Rosenborg", 45.3, 58, 40.1),
    (2021, 10, "FK Haugesund", 40.9, 46, 40.1),
    (2021, 11, "Odds Ballklubb", 40.5, 44, 43.1),
    (2021, 12, "Sarpsborg 08", 36.6, 39, 39.9),
    (2021, 13, "Sandefjord", 36.4, 38, 45.4),
    (2021, 14, "Tromsø", 34.9, 33, 37.7),
    (2021, 15, "Mjøndalen", 32.8, 33, 50.5),
    (2021, 16, "Stabæk", 32.7, 35, 63.1),
]

# Eliteserien pressing metrics from FotMob screenshots (2021-2026)
# Format: (season, team_name, poss_won_final_3rd_per_match, poss_won_midfield)
PRESSING_DATA: list[tuple[int, str, float, int]] = [
    # 2026
    (2026, "Bodø/Glimt", 5.2, 563),
    (2026, "Molde", 4.7, 630),
    (2026, "Rosenborg", 4.6, 664),
    (2026, "Brann", 4.4, 610),
    (2026, "Viking", 4.1, 607),
    (2026, "Tromsø", 4.0, 610),
    (2026, "Lillestrøm", 3.9, 576),
    (2026, "Sandefjord", 3.8, 537),
    (2026, "Fredrikstad", 3.7, 533),
    (2026, "Vålerenga", 3.6, 568),
    (2026, "Kristiansund", 3.6, 522),
    (2026, "KFUM", 3.3, 509),
    (2026, "Aalesund", 3.3, 501),
    (2026, "Start", 3.2, 521),
    (2026, "Sarpsborg 08", 3.2, 497),
    (2026, "Hamarkameratene", 3.0, 480),
    # 2025
    (2025, "Bodø/Glimt", 4.9, 582),
    (2025, "Brann", 4.6, 548),
    (2025, "Tromsø", 4.3, 537),
    (2025, "Rosenborg", 4.0, 484),
    (2025, "Sandefjord", 3.9, 549),
    (2025, "Molde", 3.9, 544),
    (2025, "Viking", 3.9, 543),
    (2025, "KFUM", 3.8, 571),
    (2025, "Fredrikstad", 3.8, 513),
    (2025, "Sarpsborg 08", 3.6, 413),
    (2025, "Bryne", 3.4, 518),
    (2025, "Vålerenga", 3.3, 512),
    (2025, "Kristiansund", 3.1, 462),
    (2025, "Hamarkameratene", 3.0, 389),
    (2025, "Strømsgodset", 2.9, 443),
    (2025, "FK Haugesund", 2.7, 478),
    # 2024
    (2024, "Brann", 4.8, 635),
    (2024, "Tromsø", 4.5, 576),
    (2024, "Molde", 4.5, 556),
    (2024, "Fredrikstad", 4.4, 480),
    (2024, "Bodø/Glimt", 4.3, 574),
    (2024, "Lillestrøm", 4.3, 573),
    (2024, "Rosenborg", 4.1, 612),
    (2024, "KFUM", 3.7, 593),
    (2024, "Sandefjord", 3.7, 578),
    (2024, "FK Haugesund", 3.7, 532),
    (2024, "Viking", 3.6, 527),
    (2024, "Sarpsborg 08", 3.6, 460),
    (2024, "Hamarkameratene", 3.4, 492),
    (2024, "Strømsgodset", 2.8, 497),
    (2024, "Kristiansund", 2.3, 434),
    (2024, "Odds Ballklubb", 2.3, 421),
    # 2023
    (2023, "Brann", 7.3, 831),
    (2023, "Sarpsborg 08", 6.2, 774),
    (2023, "Molde", 5.6, 697),
    (2023, "FK Haugesund", 5.4, 678),
    (2023, "Lillestrøm", 5.3, 690),
    (2023, "Sandefjord", 5.3, 677),
    (2023, "Tromsø", 5.2, 651),
    (2023, "Aalesund", 5.1, 643),
    (2023, "Bodø/Glimt", 4.9, 646),
    (2023, "Strømsgodset", 4.7, 652),
    (2023, "Viking", 4.5, 653),
    (2023, "Hamarkameratene", 4.5, 579),
    (2023, "Rosenborg", 4.4, 660),
    (2023, "Stabæk", 4.1, 709),
    (2023, "Vålerenga", 3.5, 642),
    (2023, "Odds Ballklubb", 3.1, 563),
    # 2022
    (2022, "Rosenborg", 5.8, 711),
    (2022, "Strømsgodset", 5.6, 623),
    (2022, "Vålerenga", 5.5, 610),
    (2022, "Bodø/Glimt", 5.2, 734),
    (2022, "Viking", 5.0, 710),
    (2022, "Sarpsborg 08", 5.0, 690),
    (2022, "Tromsø", 4.9, 606),
    (2022, "Molde", 4.8, 653),
    (2022, "FK Haugesund", 4.7, 658),
    (2022, "Hamarkameratene", 4.3, 635),
    (2022, "Sandefjord", 4.3, 606),
    (2022, "Kristiansund", 4.2, 662),
    (2022, "Lillestrøm", 4.0, 585),
    (2022, "Odds Ballklubb", 3.8, 555),
    (2022, "Aalesund", 3.7, 638),
    (2022, "Jerv", 2.9, 524),
    # 2021
    (2021, "Strømsgodset", 5.5, 710),
    (2021, "Kristiansund", 5.4, 634),
    (2021, "Bodø/Glimt", 4.8, 796),
    (2021, "Sandefjord", 4.6, 749),
    (2021, "Brann", 4.6, 722),
    (2021, "Tromsø", 4.6, 686),
    (2021, "Molde", 4.6, 685),
    (2021, "Lillestrøm", 4.6, 634),
    (2021, "Viking", 4.3, 698),
    (2021, "FK Haugesund", 4.3, 663),
    (2021, "Rosenborg", 4.2, 616),
    (2021, "Vålerenga", 4.2, 591),
    (2021, "Odds Ballklubb", 4.0, 581),
    (2021, "Sarpsborg 08", 4.0, 580),
    (2021, "Stabæk", 3.4, 560),
    (2021, "Mjøndalen", 3.0, 554),
]


def build_team_table(
    raw_rows: list[tuple[int, int, str, float, int, float]],
    pressing_rows: list[tuple[int, str, float, int]],
) -> pd.DataFrame:
    """Create complete team-season table with explicit availability flags and no NULLs."""
    df = pd.DataFrame(
        raw_rows,
        columns=["season", "xg_rank", "team_name", "xg", "goals", "xg_conceded"],
    )
    pressing_df = pd.DataFrame(
        pressing_rows,
        columns=["season", "team_name", "poss_won_final_3rd_per_match", "poss_won_midfield"],
    )

    df = df.merge(pressing_df, on=["season", "team_name"], how="left")
    has_pressing = (
        df["poss_won_final_3rd_per_match"].notna() & df["poss_won_midfield"].notna()
    ).astype(int)

    df["season"] = df["season"].fillna(0).astype(int)
    df["xg_rank"] = df["xg_rank"].fillna(0).astype(int)
    df["team_name"] = df["team_name"].fillna("").astype(str)
    df["xg"] = pd.to_numeric(df["xg"], errors="coerce").fillna(0.0).round(2)
    df["goals"] = pd.to_numeric(df["goals"], errors="coerce").fillna(0).astype(int)
    df["xg_conceded"] = pd.to_numeric(df["xg_conceded"], errors="coerce").fillna(0.0).round(2)
    df["poss_won_final_3rd_per_match"] = (
        pd.to_numeric(df["poss_won_final_3rd_per_match"], errors="coerce").fillna(0.0).round(2)
    )
    df["poss_won_midfield"] = (
        pd.to_numeric(df["poss_won_midfield"], errors="coerce").fillna(0).astype(int)
    )

    df["has_pressing_metrics"] = has_pressing
    df["has_xg_conceded_metrics"] = df["xg_conceded"].gt(0).astype(int)
    return df


def build_season_scales(team_df: pd.DataFrame) -> pd.DataFrame:
    """Compute per-season league scale metrics in long format across all 5 metrics."""
    value_vars = [
        "xg",
        "goals",
        "xg_conceded",
        "poss_won_final_3rd_per_match",
        "poss_won_midfield",
    ]
    long_df = team_df.melt(
        id_vars=["season", "team_name"],
        value_vars=value_vars,
        var_name="metric_name",
        value_name="metric_value",
    )
    long_df["metric_value"] = pd.to_numeric(long_df["metric_value"], errors="coerce").fillna(0.0)

    records: list[dict] = []
    for (season, metric_name), grp in long_df.groupby(["season", "metric_name"], sort=True):
        vals = grp["metric_value"].to_numpy(dtype=float)
        teams_count = int(len(vals))
        league_min = float(np.min(vals)) if teams_count > 0 else 0.0
        league_max = float(np.max(vals)) if teams_count > 0 else 0.0
        league_mean = float(np.mean(vals)) if teams_count > 0 else 0.0
        league_median = float(np.median(vals)) if teams_count > 0 else 0.0
        league_stddev = float(np.std(vals, ddof=1)) if teams_count > 1 else 0.0
        span = league_max - league_min

        ascending_rank = metric_name == "xg_conceded"
        ranks = grp["metric_value"].rank(ascending=ascending_rank, method="min").astype(int)
        percentiles = grp["metric_value"].rank(ascending=not ascending_rank, pct=True) * 100.0

        for idx, row in grp.iterrows():
            val = float(row["metric_value"])
            diff_vs_mean = val - league_mean
            ratio_to_mean = (val / league_mean) if league_mean != 0.0 else 0.0
            z_score = ((val - league_mean) / league_stddev) if league_stddev != 0.0 else 0.0
            min_max_scale = ((val - league_min) / span) if span != 0.0 else 0.0

            records.append({
                "season": int(season),
                "metric_name": str(metric_name),
                "team_name": str(row["team_name"]),
                "metric_value": round(val, 2),
                "league_teams_count": teams_count,
                "league_rank": int(ranks.loc[idx]),
                "league_percentile": round(float(percentiles.loc[idx]), 2),
                "league_min": round(league_min, 2),
                "league_max": round(league_max, 2),
                "league_mean": round(league_mean, 2),
                "league_median": round(league_median, 2),
                "league_stddev": round(league_stddev, 2),
                "min_max_scale": round(min_max_scale, 2),
                "diff_vs_league_mean": round(diff_vs_mean, 2),
                "ratio_to_league_mean": round(ratio_to_mean, 2),
                "z_score_season": round(z_score, 2),
            })

    scales_df = pd.DataFrame(records)
    return scales_df.fillna(0)


def main(output_dir: Path = DEFAULT_OUTPUT_DIR) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    team_df = build_team_table(RAW_SEASON_DATA, PRESSING_DATA)
    scales_df = build_season_scales(team_df)
    tromso_df = scales_df[scales_df["team_name"] == "Tromsø"].copy()

    team_csv = output_dir / "eliteserien_season_xg_goals.csv"
    scales_csv = output_dir / "eliteserien_season_scales.csv"
    tromso_csv = output_dir / "tromso_xg_goals_season_scale.csv"

    team_df.to_csv(team_csv, index=False)
    scales_df.to_csv(scales_csv, index=False)
    tromso_df.to_csv(tromso_csv, index=False)

    seasons_label = f"{int(team_df['season'].min())}-{int(team_df['season'].max())}"
    print(f"Saved team table ({len(team_df)} rows) -> {team_csv}")
    print(f"Saved season scales ({len(scales_df)} rows) -> {scales_csv}")
    print(f"Saved Tromsø season scale ({len(tromso_df)} rows) -> {tromso_csv}")
    print(f"\n--- Tromsø xG conceded {seasons_label} ---")
    cols = ["season", "metric_value", "league_rank", "league_mean", "z_score_season"]
    print(
        tromso_df[tromso_df["metric_name"] == "xg_conceded"][cols]
        .sort_values("season")
        .to_string(index=False)
    )


if __name__ == "__main__":
    main()
