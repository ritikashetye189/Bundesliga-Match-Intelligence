import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os

# Page configuration
st.set_page_config(
    page_title="Bundesliga Match Intelligence",
    page_icon="⚽",
    layout="wide"
)

# Custom dashboard styling
st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}

h1 {
    color: #163A5F;
    font-weight: 800;
}

h2, h3 {
    color: #245B78;
}

p {
    color: #334155;
}
</style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("⚽ Navigation")

page = st.sidebar.radio(
    "Select Dashboard Page",
    [
        "Home",
        "Data Overview",
        "Elo Ratings",
        "Match Predictions",
        "Monte Carlo Simulation",
        "Home Advantage Analysis",
        "Team Performance Analysis",
        "Season-wise League Comparison",
        "Season-wise Standings",
        "Goal Analysis",
        "Scoreline Analysis",
        "Team Goals Analysis",
        "Biggest Victories",
        "Highest Scoring Matches",
        "Half-wise Goals Analysis"
    ]
)

# Main heading
st.title("⚽ Bundesliga Match Intelligence")

st.subheader(
    "Elo Ratings, Match Predictions and Monte Carlo Season Simulations"
)

st.write(
    "An interactive football analytics dashboard covering "
    "the German Bundesliga and 2. Bundesliga."
)

# Home Page
if page == "Home":

    st.header("Welcome to Bundesliga Match Intelligence")

    st.write("""
    This project analyzes German football leagues using
    historical match data from 2010/11 to 2025/26.
    """)

    st.markdown("### Project Highlights")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Matches", "9,792")

    with col2:
        st.metric("Teams Analyzed", "55")

    with col3:
        st.metric("Seasons", "16")

    st.markdown("---")

    st.subheader("Project Technologies")

    st.write("""
    - Python
    - PostgreSQL
    - SQL
    - Pandas and NumPy
    - Scikit-learn
    - Elo Rating System
    - Monte Carlo Simulation
    - Streamlit
    """)

# Data Overview Page
elif page == "Data Overview":

    st.header("📊 Data Overview")

    st.write(
        "Explore the historical Bundesliga and 2. Bundesliga match dataset."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Matches", "9,792")

    with col2:
        st.metric("Goal Records", "27,983")

    with col3:
        st.metric("Total Teams", "55")

    st.markdown("---")

    st.subheader("Dataset Information")

    dataset_info = pd.DataFrame({
        "Dataset": [
            "Historical Matches",
            "Goal Records",
            "Season-wise Standings",
            "Elo Rating History",
            "Match Prediction Results",
            "Monte Carlo Results"
        ],
        "Records": [
            "9,792",
            "27,983",
            "576",
            "19,584",
            "1,959",
            "10,000 simulations"
        ]
    })

    st.dataframe(dataset_info, use_container_width=True)

# Elo Ratings Page
elif page == "Elo Ratings":

    st.header("🏆 Elo Rating Analysis")

    st.write(
        "Explore team strength rankings calculated using the Elo rating system."
    )

    elo_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "final_elo_rankings.csv"
    )

    if os.path.exists(elo_file):

        elo_df = pd.read_csv(elo_file)

        elo_history_file = os.path.join(
            os.path.dirname(__file__),
            "..",
            "data",
            "processed",
            "elo_rating_history.csv"
        )

        elo_history_df = pd.read_csv(elo_history_file)

        elo_history_df["match_date"] = pd.to_datetime(
            elo_history_df["match_date"]
        )

        elo_history_df["season"] = elo_history_df[
            "match_date"
        ].dt.year

        available_seasons = sorted(
            elo_history_df["season"].unique(),
            reverse=True
        )

        selected_elo_season = st.selectbox(
            "Select Elo Season",
            ["All Seasons"] + available_seasons
        )

        if selected_elo_season != "All Seasons":
            filtered_elo_df = elo_history_df[
                elo_history_df["season"] == selected_elo_season
            ]
        else:
            filtered_elo_df = elo_history_df

        st.subheader("Final Elo Rankings")
     
        st.markdown("---")

        st.subheader("Top 10 Teams by Elo Rating")

        top_10 = elo_df.nlargest(10, "elo_rating")

        fig = px.bar(
            top_10.sort_values("elo_rating"),
            x="elo_rating",
            y="team_name",
            orientation="h",
            title="Top 10 Bundesliga Teams",
            labels={
                "elo_rating": "Elo Rating",
                "team_name": "Team"
            }
        )

        st.plotly_chart(fig, use_container_width=True)
 
        st.subheader("Historical Elo Ratings by Season")

        latest_season_ratings = (
            filtered_elo_df
            .sort_values("match_date")
            .groupby("team_name")
            .tail(1)
            .sort_values("rating_after", ascending=False)
            .head(10)
        )

        historical_chart = px.bar(
            latest_season_ratings,
            x="team_name",
            y="rating_after",
            title="Top 10 Teams by Elo Rating",
            text="rating_after"
        )

        historical_chart.update_layout(
            xaxis_title="Team",
            yaxis_title="Elo Rating",
            xaxis_tickangle=-45
        )

        st.plotly_chart(
            historical_chart,
            use_container_width=True
        )

        st.dataframe(
            elo_df,
            use_container_width=True
        )

    else:
        st.error("Elo rankings file not found!")

# Match Predictions Page
elif page == "Match Predictions":

    st.header("⚽ Match Outcome Predictions")

    st.write(
        "Explore historical match predictions using the Elo-based "
        "Logistic Regression model."
    )

    prediction_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "elo_match_prediction_results.csv"
    )

    if os.path.exists(prediction_file):

        prediction_df = pd.read_csv(prediction_file)

        seasons = sorted(
            prediction_df["season"].unique(),
            reverse=True
        )

        selected_season = st.selectbox(
            "Select Season",
            ["All Seasons"] + seasons
        )

        if selected_season != "All Seasons":
            prediction_df = prediction_df[
                prediction_df["season"] == selected_season
            ]

        correct = (
            prediction_df["match_result"]
            == prediction_df["predicted_result"]
        ).sum()

        accuracy = correct / len(prediction_df) * 100

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Test Matches", len(prediction_df))

        with col2:
            st.metric("Prediction Accuracy", f"{accuracy:.2f}%")

        st.markdown("---")

        st.subheader("Historical Prediction Results")

        st.dataframe(
            prediction_df,
            use_container_width=True
        )

    else:
        st.error("Match prediction results file not found!")

# Monte Carlo Simulation Page
elif page == "Monte Carlo Simulation":

    st.header("🎲 Monte Carlo Season Simulation")

    st.write(
        "Explore Bundesliga season outcomes using 10,000 "
        "Monte Carlo simulations based on Elo match probabilities."
    )

    simulation_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "monte_carlo_simulation_results.csv"
    )

    if os.path.exists(simulation_file):

        simulation_df = pd.read_csv(simulation_file)
 
        
        st.markdown("### Simulation Summary")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Simulations Run", "10,000")

        with col2:
            st.metric("Teams Analyzed", "18")

        with col3:
            st.metric("Fixtures per Simulation", "306")

        st.subheader("Simulation Results")

        st.dataframe(
            simulation_df,
            use_container_width=True
        )

        st.markdown("---")

        st.subheader("🏆 Bundesliga Title Winning Probability")

        title_chart = px.bar(
            simulation_df.sort_values(
                "title_win_probability",
                ascending=True
            ),
            x="title_win_probability",
            y="team_name",
            orientation="h",
            title="Title Winning Probability by Team",
            labels={
                "title_win_probability": "Title Probability (%)",
                "team_name": "Team"
            }
        )

        st.plotly_chart(title_chart, use_container_width=True)

        st.markdown("---")

        st.subheader("🏅 Top 4 Qualification Probability")

        top_four_chart = px.bar(
            simulation_df.sort_values(
                "top_four_probability",
                ascending=True
            ),
            x="top_four_probability",
            y="team_name",
            orientation="h",
            title="Top 4 Probability by Team",
            labels={
                "top_four_probability": "Top 4 Probability (%)",
                "team_name": "Team"
            }
        )

        st.plotly_chart(top_four_chart, use_container_width=True)

        st.markdown("---")

        st.subheader("⚠️ Relegation Probability")

        relegation_chart = px.bar(
            simulation_df.sort_values(
                "relegation_probability",
                ascending=True
            ),
            x="relegation_probability",
            y="team_name",
            orientation="h",
            title="Bottom 2 Probability by Team",
            labels={
                "relegation_probability": "Relegation Probability (%)",
                "team_name": "Team"
            }
        )

        st.plotly_chart(relegation_chart, use_container_width=True)

    else:
        st.error("Monte Carlo results file not found!")

# Home Advantage Analysis Page
elif page == "Home Advantage Analysis":

    st.header("🏟️ Home Advantage Analysis")

    st.write(
        "Compare home and away performance across both German leagues."
    )

    home_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "home_advantage_by_league.csv"
    )

    if os.path.exists(home_file):

        home_df = pd.read_csv(home_file)

        st.subheader("Home Advantage by League")

        st.dataframe(
            home_df,
            use_container_width=True
        )

        st.markdown("---")

        st.subheader("Home Win Percentage by League")

        home_chart = px.bar(
            home_df,
            x="league_shortcut",
            y="home_win_percentage",
            title="Home Win Percentage Comparison",
            labels={
                "league_shortcut": "League",
                "home_win_percentage": "Home Win Percentage (%)"
            },
            text="home_win_percentage"
        )

        st.plotly_chart(home_chart, use_container_width=True)

    else:
        st.error("Home advantage data file not found!")

# Team Performance Analysis Page
elif page == "Team Performance Analysis":

    st.header("🏆 Team Performance Analysis")

    st.write(
        "Analyze team performance across Bundesliga and 2. Bundesliga seasons."
    )

    performance_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "team_performance_analysis.csv"
    )

    if os.path.exists(performance_file):

        performance_df = pd.read_csv(performance_file)

        team_search = st.text_input(
            "Search Team",
            placeholder="Enter team name...",
            key="performance_team_search"
        )

        filtered_performance_df = performance_df.copy()

        if team_search.strip():
            filtered_performance_df = filtered_performance_df[
                filtered_performance_df["team_name"].str.contains(
                    team_search.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        st.subheader("Historical Team Performance")

        st.dataframe(
            filtered_performance_df,
            use_container_width=True
        )

        st.markdown("---")

        st.subheader("Top 10 Teams by Total Points")

        top_teams = filtered_performance_df.nlargest(10, "points")

        performance_chart = px.bar(
            top_teams.sort_values("points"),
            x="points",
            y="team_name",
            orientation="h",
            title="Top 10 Teams by Points",
            labels={
                "points": "Total Points",
                "team_name": "Team"
            }
        )

        st.plotly_chart(performance_chart, use_container_width=True)

    else:
        st.error("Team performance data file not found!")

# Season-wise League Comparison Page
elif page == "Season-wise League Comparison":

    st.header("📈 Season-wise League Comparison")

    st.write(
        "Compare average goals per match across Bundesliga seasons."
    )

    season_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "season_league_goals_comparison.csv"
    )

    if os.path.exists(season_file):

        season_df = pd.read_csv(season_file)

        selected_comparison_season = st.selectbox(
            "Select Season",
            ["All Seasons"] + sorted(
                season_df["season"].unique().tolist(),
                reverse=True
            ),
            key="comparison_season_filter"
        )

        if selected_comparison_season != "All Seasons":
            filtered_season_df = season_df[
                season_df["season"] == selected_comparison_season
            ]
        else:
            filtered_season_df = season_df.copy()

        st.subheader("Season-wise Goal Comparison")

        st.dataframe(
            filtered_season_df,
            use_container_width=True
        )

        st.markdown("---")

        st.subheader("Average Goals per Match by Season")

        season_long_df = filtered_season_df.melt(
            id_vars=["season"],
            value_vars=["bl1", "bl2"],
            var_name="League",
            value_name="Average Goals"
        )

        season_chart = px.line(
            season_long_df,
            x="season",
            y="Average Goals",
            color="League",
            markers=True,
            title="Bundesliga vs 2. Bundesliga",
            labels={
                "season": "Season",
                "Average Goals": "Average Goals per Match",
                "League": "League"
            }
        )

        st.plotly_chart(season_chart, use_container_width=True)

    else:
        st.error("Season comparison file not found!")

# Season-wise Standings Page
elif page == "Season-wise Standings":

    st.header("🏆 Season-wise League Standings")

    st.write(
        "Explore historical league tables for Bundesliga and 2. Bundesliga."
    )

    standings_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "season_wise_league_standings.csv"
    )

    if os.path.exists(standings_file):

        standings_df = pd.read_csv(standings_file)

        team_search = st.text_input(
            "Search Team",
            placeholder="Enter team name..."
        )

        col1, col2 = st.columns(2)

        with col1:
            selected_season = st.selectbox(
                "Select Season",
                sorted(standings_df["season"].unique(), reverse=True)
            )

        with col2:
            selected_league = st.selectbox(
                "Select League",
                ["bl1", "bl2"]
            )

        filtered_df = standings_df[
            (standings_df["season"] == selected_season) &
            (standings_df["league_shortcut"] == selected_league)
        ]

        if team_search.strip():
            filtered_df = filtered_df[
                filtered_df["team_name"].str.contains(
                    team_search.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        st.subheader("League Table")

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        st.subheader("Top 10 Teams by Points")

        top_10_standings = filtered_df.nlargest(10, "points")

        standings_chart = px.bar(
            top_10_standings.sort_values("points"),
            x="points",
            y="team_name",
            orientation="h",
            title="Top 10 Teams",
            labels={
                "points": "Points",
                "team_name": "Team"
            }
        )

        st.plotly_chart(
            standings_chart,
            use_container_width=True
        )

    else:
        st.error("Season-wise standings file not found!")

# Goal Analysis Page
elif page == "Goal Analysis":

    st.header("⚽ Goal Analysis")

    st.write(
        "Explore goal-scoring trends across Bundesliga and 2. Bundesliga."
    )

    goals_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "league_goals_analysis.csv"
    )

    if os.path.exists(goals_file):

        goals_df = pd.read_csv(goals_file)

        selected_goal_league = st.selectbox(
            "Select League",
            ["All Leagues", "bl1", "bl2"],
            key="goal_league_filter"
        )

        filtered_goals_df = goals_df.copy()

        if selected_goal_league != "All Leagues":
            filtered_goals_df = goals_df[
                goals_df["league_shortcut"] == selected_goal_league
            ]

        st.subheader("Goals by League")

        st.dataframe(
            filtered_goals_df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        st.subheader("Total Goals by League")

        goals_chart = px.bar(
            filtered_goals_df,
            x="league_shortcut",
            y="total_goals",
            title="Total Goals: Bundesliga vs 2. Bundesliga",
            labels={
                "league_shortcut": "League",
                "total_goals": "Total Goals"
            },
            text="total_goals"
        )

        st.plotly_chart(goals_chart, use_container_width=True)

    else:
        st.error("Goal analysis file not found!")

# Scoreline Analysis Page
elif page == "Scoreline Analysis":

    st.header("📊 Scoreline Analysis")

    st.write(
        "Explore the most common final scorelines in German football."
    )

    score_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "score_frequency_analysis.csv"
    )

    if os.path.exists(score_file):

        score_df = pd.read_csv(score_file)

        score_search = st.text_input(
            "Search Scoreline",
            placeholder="Enter scoreline (e.g. 1-1)...",
            key="scoreline_search"
        )

        filtered_score_df = score_df.copy()

        if score_search.strip():
            filtered_score_df = filtered_score_df[
                filtered_score_df.iloc[:, 0].astype(str).str.contains(
                    score_search.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        st.subheader("Most Frequent Match Scorelines")

        st.dataframe(
            filtered_score_df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Top 10 Most Common Scorelines")

        top_scores = filtered_score_df.head(10)

        score_chart = px.bar(
            top_scores,
            x=top_scores.columns[0],
            y=top_scores.columns[1],
            title="Top 10 Most Frequent Match Scorelines",
            text=top_scores.columns[1]
        )

        st.plotly_chart(score_chart, use_container_width=True)

    else:
        st.error("Scoreline analysis file not found!")

# Team Goals Analysis Page
elif page == "Team Goals Analysis":

    st.header("⚽ Team Goals Analysis")

    st.write(
        "Explore the total goals scored by teams across both Bundesliga leagues."
    )

    team_goals_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "team_goals_analysis.csv"
    )

    if os.path.exists(team_goals_file):

        team_goals_df = pd.read_csv(team_goals_file)

        team_search = st.text_input(
            "Search Team",
            placeholder="Enter team name...",
            key="team_goals_search"
        )

        filtered_team_goals_df = team_goals_df.copy()

        if team_search.strip():
            filtered_team_goals_df = filtered_team_goals_df[
                filtered_team_goals_df["team_name"].str.contains(
                    team_search.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        st.subheader("Team Goals Statistics")

        st.dataframe(
            filtered_team_goals_df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Top 10 Teams by Total Goals")

        top_goal_teams = filtered_team_goals_df.head(10)

        team_goals_chart = px.bar(
            top_goal_teams,
            x="team_name",
            y="goals_scored",
            title="Top 10 Goal-Scoring Teams",
            text="goals_scored"
        )

        team_goals_chart.update_layout(
            xaxis_title="Team",
            yaxis_title="Goals Scored",
            xaxis_tickangle=-45
        )

        st.plotly_chart(
            team_goals_chart,
            use_container_width=True
        )

    else:
        st.error("Team goals analysis file not found!")

# Biggest Victories Page
elif page == "Biggest Victories":

    st.header("🏆 Biggest Victories")

    st.write(
        "Explore the biggest winning margins in Bundesliga and 2. Bundesliga history."
    )

    victories_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "biggest_victories_analysis.csv"
    )

    if os.path.exists(victories_file):

        victories_df = pd.read_csv(victories_file)

        victory_team_search = st.text_input(
            "Search Team",
            placeholder="Enter team name...",
            key="victory_team_search"
        )

        filtered_victories_df = victories_df.copy()

        if victory_team_search.strip():
            filtered_victories_df = filtered_victories_df[
                filtered_victories_df["home_team"].str.contains(
                    victory_team_search.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
                |
                filtered_victories_df["away_team"].str.contains(
                    victory_team_search.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        
        st.subheader("Largest Winning Margins")

        st.dataframe(
            filtered_victories_df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Top 10 Biggest Victories")

        top_victories = filtered_victories_df.sort_values(
            by="goal_difference",
            ascending=False
        ).head(10)
           
        victory_chart = px.bar(
            top_victories,
            x="goal_difference",
            y="match",
            orientation="h",
            title="Top 10 Biggest Victories by Goal Difference",
            text="goal_difference"
        )

        victory_chart.update_layout(
            xaxis_title="Winning Margin (Goals)",
            yaxis_title="Match",
            yaxis=dict(autorange="reversed")
        )

        st.plotly_chart(
            victory_chart,
            use_container_width=True
        )

    else:
        st.error("Biggest victories file not found!")

# Highest Scoring Matches Page
elif page == "Highest Scoring Matches":

    st.header("🔥 Highest Scoring Matches")

    st.write(
        "Explore matches with the highest combined goals "
        "in Bundesliga and 2. Bundesliga history."
    )

    highest_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "highest_scoring_matches_analysis.csv"
    )

    if os.path.exists(highest_file):

        highest_df = pd.read_csv(highest_file)

        highest_team_search = st.text_input(
            "Search Team",
            placeholder="Enter team name...",
            key="highest_team_search"
        )

        filtered_highest_df = highest_df.copy()

        if highest_team_search.strip():
            filtered_highest_df = filtered_highest_df[
                filtered_highest_df["home_team"].str.contains(
                    highest_team_search.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
                |
                filtered_highest_df["away_team"].str.contains(
                    highest_team_search.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        

        st.subheader("Highest Goal-Scoring Matches")

        st.dataframe(
            filtered_highest_df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Top 10 Highest Scoring Matches")

        top_matches = filtered_highest_df.head(10)

        highest_chart = px.bar(
            top_matches,
            x=top_matches.columns[0],
            y=top_matches.columns[-1],
            title="Top 10 Highest Scoring Matches",
            text=top_matches.columns[-1]
        )

        st.plotly_chart(
            highest_chart,
            use_container_width=True
        )

    else:
        st.error("Highest scoring matches file not found!")

# Half-wise Goals Analysis Page
elif page == "Half-wise Goals Analysis":

    st.header("⚽ Half-wise Goals Analysis")

    st.write(
        "Compare the distribution of recorded goals across different match periods."
    )

    half_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "processed",
        "half_goals_analysis.csv"
    )

    if os.path.exists(half_file):

        half_df = pd.read_csv(half_file)

        selected_half = st.selectbox(
            "Select Match Period",
            ["All Periods"] + half_df["match_half"].unique().tolist(),
            key="half_period_filter"
        )

        if selected_half != "All Periods":
            filtered_half_df = half_df[
                half_df["match_half"] == selected_half
            ]
        else:
            filtered_half_df = half_df.copy()

        

        st.subheader("Goals by Match Period")

        st.dataframe(
            filtered_half_df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Goals Distribution by Match Period")

        half_chart = px.pie(
            filtered_half_df,
            names=half_df.columns[0],
            values=half_df.columns[1],
            title="Distribution of Recorded Goals",
            hole=0.4
        )

        st.plotly_chart(
            half_chart,
            use_container_width=True
        )

    else:
        st.error("Half-wise goals analysis file not found!")