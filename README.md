# tromso-il-pressing-xg-2021-2025
Eliteserien pressing &amp; xG profiling for Tromsø IL across five post-promotion seasons (2021–2025)
# Tromsø IL Pressing & xG Analysis (Eliteserien, 2021–2026)


End-to-end football analytics & Business Intelligence project profiling Tromsø IL's pressing, expected goals (xG), goals, and expected goals conceded (xGA) in Eliteserien using Python, SQL Server, and Power BI.

## Overview

The analysis starts in 2021 as Tromsø IL's first season back in Eliteserien after promotion, establishing a post-promotion baseline and tracking league-relative scaling through 2026.

The project focuses on three core analytical questions:
1. **How does Tromsø IL's attacking output (xG, goals) compare against the rest of Eliteserien each season?**
2. **How strong is Tromsø IL's defensive profile (xG conceded) relative to league norms and Z-scores?**
3. **How do final-third recoveries and midfield possessions scale across seasons?**

### Scope & Metrics Covered
- **Competition:** Eliteserien (16 clubs per season).
- **Seasons in dataset:** 2021–2026 (baseline anchored at Tromsø IL's 2021 post-promotion return).
- **Metrics analyzed (5):**
  - `xg` (expected goals)
  - `goals` (goals scored)
  - `xg_conceded` (expected goals conceded; ranked ascending so lower is better)
  - `poss_won_final_3rd_per_match` (final-third possession recoveries per match)
  - `poss_won_midfield` (midfield possession recoveries)

## Repository Structure

- `python/build_tromso_eliteserien_data.py`
- `sql/01_create_tables.sql`
- `sql/02_vw_tromso_xg_goals_season_scale.sql`
- `sql/03_verify_tromso_tables.sql`
- `README.md`

## Pipeline & Methodology

1. **Table Construction (`python/build_tromso_eliteserien_data.py`)**
   - Merges season attacking/defensive rows (`season`, `xg_rank`, `team_name`, `xg`, `goals`, `xg_conceded`) with pressing data (`poss_won_final_3rd_per_match`, `poss_won_midfield`), derives explicit availability flags (`has_pressing_metrics`, `has_xg_conceded_metrics`), and enforces zero-filled BI-safe outputs.
2. **Season Scaling (`build_season_scales`)**
   - Melts the five metrics into long format and computes per-season league summary statistics (`min`, `max`, `mean`, `median`, `stddev`), `league_rank`, `league_percentile`, `min_max_scale`, `diff_vs_league_mean`, `ratio_to_league_mean`, and `z_score_season`.
3. **CSV Exports**
   - Writes `eliteserien_season_xg_goals.csv`, `eliteserien_season_scales.csv`, and `tromso_xg_goals_season_scale.csv` to the configured output directory (`TROMSO_OUTPUT_DIR` or `data/processed`).
4. **SQL Server Schema, View & Verification (`sql/`)**
   - Targets the `[Tromso_HighTurnovers_2021_2026]` database and validates row counts, season bounds, and distinct metric coverage via `dbo.tromso_xg_goals_season_scale` and `dbo.vw_tromso_xg_goals_season_scale`.

## Report Slides

Exported Power BI report screenshots (replace/add PNG files once finalized so the embedded links render on GitHub):

- **`slide_01_tromso_overview.png` — Post-Promotion Trajectory & KPIs:** Executive summary anchoring the 2021–2026 timeline, headline league ranks, and season-over-season shifts in `xg`, `goals`, and `xg_conceded`.

  ![Tromsø IL Overview](slide_01_tromso_overview.png)

- **`slide_02_xg_vs_xga_scaling.png` — Attacking vs. Defensive League Scaling:** Season-by-season comparison of Tromsø IL against Eliteserien averages and min–max ranges, highlighting finishing variance (`goals` vs. `xg`) and defensive resilience (`xg_conceded`, where lower is better).

  ![xG vs xGA Scaling](slide_02_xg_vs_xga_scaling.png)

- **`slide_03_pressing_and_turnovers.png` — Pressing Intensity & Z-Score Profile:** Tracks `poss_won_final_3rd_per_match` and `poss_won_midfield` alongside `z_score_season` and `league_percentile` to show whether high turnovers consistently translated into better territorial control.

  ![Pressing and Turnovers](slide_03_pressing_and_turnovers.png)

## Data Attribution & Notes

- **Source & Usage:** Reference season and pressing figures come from FotMob screenshots for non-commercial portfolio and analytical demonstration purposes.
- **AI Assistance & Verification:** Code and SQL scripts were drafted with AI assistance and manually verified for data hygiene, edge cases, and scaling logic.
