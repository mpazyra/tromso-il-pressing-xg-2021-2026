-- sql/01_create_tables.sql
IF DB_ID(N'Tromso_HighTurnovers_2021_2026') IS NULL
    CREATE DATABASE [Tromso_HighTurnovers_2021_2026];
GO

USE [Tromso_HighTurnovers_2021_2026];
GO

IF OBJECT_ID(N'dbo.tromso_xg_goals_season_scale', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.tromso_xg_goals_season_scale (
        season               INT           NOT NULL,
        metric_name          VARCHAR(64)   NOT NULL,
        team_name            NVARCHAR(100) NOT NULL,
        metric_value         DECIMAL(10,2) NOT NULL,
        league_teams_count   INT           NOT NULL,
        league_rank          INT           NOT NULL,
        league_percentile    DECIMAL(6,2)  NOT NULL,
        league_min           DECIMAL(10,2) NOT NULL,
        league_max           DECIMAL(10,2) NOT NULL,
        league_mean          DECIMAL(10,2) NOT NULL,
        league_median        DECIMAL(10,2) NOT NULL,
        league_stddev        DECIMAL(10,2) NOT NULL,
        min_max_scale        DECIMAL(6,2)  NOT NULL,
        diff_vs_league_mean  DECIMAL(10,2) NOT NULL,
        ratio_to_league_mean DECIMAL(6,2)  NOT NULL,
        z_score_season       DECIMAL(6,2)  NOT NULL,
        CONSTRAINT PK_tromso_xg_goals_season_scale PRIMARY KEY (season, metric_name, team_name)
    );
END;
GO
