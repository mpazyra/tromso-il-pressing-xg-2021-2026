# Tromsø IL Ball Recoveries & xG Analysis (Eliteserien, 2021–2026)

End-to-end football analytics & Business Intelligence project profiling Tromsø IL's ball recoveries, expected goals (xG), and expected goals conceded (xGA) in Eliteserien using Python, SQL Server, and Power BI.

**Personal & portfolio use only.** Independent sports analytics project; no raw source datasets are redistributed in this repository, and the project is not affiliated with, endorsed by, or licensed from third-party data providers.

## Overview

The analysis starts in 2021 as Tromsø IL's first season back in Eliteserien after promotion, establishing a post-promotion baseline and tracking league-relative scaling and exploratory correlations through 2026.

The project focuses on three core analytical questions:
1. **How does Tromsø IL's attacking and defensive xG profile evolve across seasons?** (`xG For` vs. `xG Against` and seasonal `xG Difference`).
2. **How do final-third and midfield recoveries compare against Eliteserien averages?** (Per-match levels and percentage deviations from seasonal league norms).
3. **Are season-level ball recoveries associated with xG For or xG Against?** (Exploratory Pearson correlations and $R^2$ across $n = 6$ seasons).

### Scope & Metrics Covered
- **Competition:** Norwegian Eliteserien (16 clubs per season).
- **Seasons in dataset:** 2021–2026 (baseline anchored at Tromsø IL's 2021 post-promotion return).
- **Reported metrics (4):**
  - `xg` (expected goals / `xG For`)
  - `xg_conceded` (expected goals conceded / `xG Against`; ranked ascending so lower is better)
  - `poss_won_final_3rd_per_match` (final-third possession recoveries per match)
  - `poss_won_midfield` (midfield possession recoveries)
- **Note on raw ingestion:** Goals are retained in the raw Python table for completeness, but the final report and correlation analysis focus strictly on xG metrics and ball recoveries.

## Repository Structure

- `python/build_tromso_eliteserien_data.py`
- `sql/01_create_tables.sql`
- `sql/02_vw_tromso_xg_goals_season_scale.sql`
- `sql/03_verify_tromso_tables.sql`
- `slide_01_tromso_overview.png`
- `slide_02_xg_performance.png`
- `slide_03_ball_recoveries.png`
- `slide_04_recoveries_vs_xg.png`
- `README.md`

## Pipeline & Methodology

1. **Table Construction (`python/build_tromso_eliteserien_data.py`)**
   - Merges season attacking/defensive rows (`season`, `xg_rank`, `team_name`, `xg`, `goals`, `xg_conceded`) with pressing data (`poss_won_final_3rd_per_match`, `poss_won_midfield`), derives explicit availability flags (`has_pressing_metrics`, `has_xg_conceded_metrics`), and enforces zero-filled BI-safe outputs.
2. **Season Scaling (`build_season_scales`)**
   - Melts the tracked metrics into long format and computes per-season league summary statistics (`min`, `max`, `mean`, `median`, `stddev`), `league_rank`, `league_percentile`, `min_max_scale`, `diff_vs_league_mean`, `ratio_to_league_mean`, and `z_score_season`.
3. **CSV Exports**
   - Writes `eliteserien_season_xg_goals.csv`, `eliteserien_season_scales.csv`, and `tromso_xg_goals_season_scale.csv` to the configured output directory (`TROMSO_OUTPUT_DIR` or `data/processed`).
4. **SQL Server Schema, View & Verification (`sql/`)**
   - Targets the `[Tromso_HighTurnovers_2021_2026]` database and validates row counts, season bounds, and distinct metric coverage via `dbo.tromso_xg_goals_season_scale` and `dbo.vw_tromso_xg_goals_season_scale`.

## Report Slides

- **`slide_01_tromso_overview.png` — Title, Scope & Research Objectives:** Introduces the 2021–2026 Eliteserien study anchored on Tromsø IL's post-promotion return, outlining the three core objectives (attacking xG, defensive xG conceded, and seasonal evolution of ball recoveries) alongside FotMob attribution.

  ![Tromsø IL Overview](slide_01_tromso_overview.png)

- **`slide_02_xg_performance.png` — xG For vs. xG Against & Seasonal Balance:** Pairs the multi-season `xG For` vs. `xG Against` trendlines with `xG Difference` bars, highlighting attacking growth peaking in 2025–2026, defensive volatility (worst balance in 2024), and the strongest differential in 2025 (~+20 xG).

  ![xG Performance](slide_02_xg_performance.png)

- **`slide_03_ball_recoveries.png` — Ball Recovery Trends vs. League Benchmarks:** Compares Tromsø IL's final-third and midfield recoveries per match against seasonal Eliteserien averages and shows percentage deviations, noting consistent final-third superiority (peaking relatively in 2024) and a rebound above average in both zones from 2024 onward.

  ![Ball Recoveries](slide_03_ball_recoveries.png)

- **`slide_04_recoveries_vs_xg.png` — Exploratory Correlations & Limitations:** Displays four scatter/trend panels with Pearson $r$ and $R^2$ across six seasons ($n = 6$), showing negative associations with `xG For` (strongest for final-third recoveries: $r = -0.71$, $R^2 = 0.51$; midfield: $r = -0.59$, $R^2 = 0.35$) and weaker links to `xG Against` (final-third: $r = -0.44$, $R^2 = 0.19$; midfield: $r = -0.05$, $R^2 = 0.00$), with explicit caveats on sample size and confounding controls.

  ![Recoveries vs xG](slide_04_recoveries_vs_xg.png)

## Data Attribution & Notes

- **Source & Usage:** Reference season and pressing figures come from FotMob screenshots for non-commercial portfolio and analytical demonstration purposes.
- **AI Assistance & Verification:** Code and SQL scripts were drafted with AI assistance and manually verified for data hygiene, edge cases, and scaling logic.
