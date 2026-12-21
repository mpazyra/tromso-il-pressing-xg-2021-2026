-- sql/02_vw_tromso_xg_goals_season_scale.sql
USE [Tromso_HighTurnovers_2021_2026];
GO

CREATE OR ALTER VIEW dbo.vw_tromso_xg_goals_season_scale AS
SELECT
    season,
    metric_name,
    team_name,
    metric_value,
    league_teams_count,
    league_rank,
    league_percentile,
    league_min,
    league_max,
    league_mean,
    league_median,
    league_stddev,
    min_max_scale,
    diff_vs_league_mean,
    ratio_to_league_mean,
    z_score_season,
    CASE
        WHEN metric_name = 'xg_conceded' THEN -z_score_season
        ELSE z_score_season
    END AS aligned_z_score_season
FROM dbo.tromso_xg_goals_season_scale;
GO
