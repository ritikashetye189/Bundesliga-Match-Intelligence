
-- ==========================================
-- BUNDESLIGA MATCH INTELLIGENCE
-- DATABASE SCHEMA
-- ==========================================

CREATE TABLE IF NOT EXISTS dim_league (
    league_id INTEGER PRIMARY KEY,
    league_name VARCHAR(100),
    league_shortcut VARCHAR(10) NOT NULL
);

CREATE TABLE IF NOT EXISTS dim_team (
    team_id INTEGER PRIMARY KEY,
    team_name VARCHAR(150) NOT NULL,
    short_name VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS dim_venue (
    venue_id INTEGER PRIMARY KEY,
    city VARCHAR(100),
    stadium VARCHAR(200)
);

CREATE TABLE IF NOT EXISTS fact_match (
    match_id INTEGER PRIMARY KEY,
    league_id INTEGER REFERENCES dim_league(league_id),
    season INTEGER NOT NULL,
    match_date TIMESTAMP,
    match_date_utc TIMESTAMPTZ,
    match_finished BOOLEAN,
    matchday_id INTEGER,
    matchday_name VARCHAR(100),

    home_team_id INTEGER REFERENCES dim_team(team_id),
    away_team_id INTEGER REFERENCES dim_team(team_id),

    home_score INTEGER,
    away_score INTEGER,
    home_half_time_score INTEGER,
    away_half_time_score INTEGER,

    match_result VARCHAR(20),
    total_goals INTEGER,

    venue_id INTEGER REFERENCES dim_venue(venue_id),
    number_of_viewers BIGINT,

    CHECK (home_score IS NULL OR home_score >= 0),
    CHECK (away_score IS NULL OR away_score >= 0),
    CHECK (home_team_id IS NULL OR away_team_id IS NULL
           OR home_team_id <> away_team_id)
);

CREATE TABLE IF NOT EXISTS fact_goal (
    goal_id INTEGER PRIMARY KEY,
    match_id INTEGER REFERENCES fact_match(match_id),
    goal_minute INTEGER,
    scorer_id INTEGER,
    scorer_name VARCHAR(150),
    scoring_team_id INTEGER REFERENCES dim_team(team_id),
    score_team1 INTEGER,
    score_team2 INTEGER,
    is_penalty BOOLEAN,
    is_own_goal BOOLEAN,
    is_overtime BOOLEAN
);

CREATE TABLE IF NOT EXISTS table_validation (
    validation_id BIGSERIAL PRIMARY KEY,
    league_id INTEGER REFERENCES dim_league(league_id),
    season INTEGER NOT NULL,
    team_id INTEGER REFERENCES dim_team(team_id),
    calculated_points INTEGER,
    official_points INTEGER,
    points_difference INTEGER,
    validation_date TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS elo_rating (
    elo_id BIGSERIAL PRIMARY KEY,
    team_id INTEGER REFERENCES dim_team(team_id),
    league_id INTEGER REFERENCES dim_league(league_id),
    season INTEGER NOT NULL,
    match_id INTEGER REFERENCES fact_match(match_id),
    rating_before DOUBLE PRECISION,
    rating_after DOUBLE PRECISION,
    rating_date TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS sim_results (
    simulation_id BIGSERIAL PRIMARY KEY,
    league_id INTEGER REFERENCES dim_league(league_id),
    season INTEGER NOT NULL,
    team_id INTEGER REFERENCES dim_team(team_id),
    simulation_runs INTEGER,
    expected_points DOUBLE PRECISION,
    title_probability DOUBLE PRECISION,
    top_four_probability DOUBLE PRECISION,
    relegation_probability DOUBLE PRECISION,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS etl_run_log (
    run_id BIGSERIAL PRIMARY KEY,
    pipeline_name VARCHAR(100),
    run_status VARCHAR(30),
    started_at TIMESTAMPTZ,
    completed_at TIMESTAMPTZ,
    records_processed INTEGER,
    error_message TEXT
);

CREATE TABLE IF NOT EXISTS dq_results (
    dq_id BIGSERIAL PRIMARY KEY,
    run_id BIGINT REFERENCES etl_run_log(run_id),
    check_name VARCHAR(150),
    check_status VARCHAR(30),
    failed_records INTEGER,
    details TEXT,
    checked_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);
