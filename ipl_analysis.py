import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

# load the two main datasets
matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")

# basic cleanup - drop rows with missing winner info
matches = matches.dropna(subset=["winner"])

# -------------------------------------------------------
# section 1: team win rates
# -------------------------------------------------------

total_matches = pd.concat([
    matches["team1"],
    matches["team2"]
]).value_counts().reset_index()
total_matches.columns = ["team", "total_played"]

wins = matches["winner"].value_counts().reset_index()
wins.columns = ["team", "wins"]

team_stats = pd.merge(wins, total_matches, on="team")
team_stats["win_rate"] = (team_stats["wins"] / team_stats["total_played"] * 100).round(2)
team_stats = team_stats.sort_values("win_rate", ascending=False).head(10)

print("top 10 teams by win rate:")
print(team_stats[["team", "wins", "total_played", "win_rate"]].to_string(index=False))

# -------------------------------------------------------
# section 2: top run scorers overall
# -------------------------------------------------------

# column is 'batter' in this version of the dataset
batsman_runs = deliveries.groupby("batter")["batsman_runs"].sum().reset_index()
batsman_runs.columns = ["batter", "total_runs"]
batsman_runs = batsman_runs.sort_values("total_runs", ascending=False).head(10)

print("\ntop 10 run scorers:")
print(batsman_runs.to_string(index=False))

# -------------------------------------------------------
# section 3: strike rate for top scorers
# -------------------------------------------------------

balls_faced = deliveries.groupby("batter")["ball"].count().reset_index()
balls_faced.columns = ["batter", "balls_faced"]

batsman_stats = pd.merge(batsman_runs, balls_faced, on="batter")
batsman_stats["strike_rate"] = (batsman_stats["total_runs"] / batsman_stats["balls_faced"] * 100).round(2)

print("\ntop 10 scorers with strike rate:")
print(batsman_stats[["batter", "total_runs", "balls_faced", "strike_rate"]].to_string(index=False))

# -------------------------------------------------------
# section 4: per-season run trends (top 5 batsmen)
# -------------------------------------------------------

# merge deliveries with match season info
deliveries_with_season = deliveries.merge(
    matches[["id", "season"]], left_on="match_id", right_on="id"
)

top5_batsmen = batsman_runs["batter"].head(5).tolist()

season_runs = deliveries_with_season[
    deliveries_with_season["batter"].isin(top5_batsmen)
].groupby(["season", "batter"])["batsman_runs"].sum().reset_index()

season_runs.columns = ["season", "batter", "runs"]

# sort seasons properly
season_runs = season_runs.sort_values("season")

print("\nper-season runs for top 5 batsmen (sample):")
print(season_runs.head(15).to_string(index=False))

# -------------------------------------------------------
# section 5: matches per season
# -------------------------------------------------------

matches_per_season = matches.groupby("season")["id"].count().reset_index()
matches_per_season.columns = ["season", "match_count"]
matches_per_season = matches_per_season.sort_values("season")

print("\nmatches per season:")
print(matches_per_season.to_string(index=False))

# -------------------------------------------------------
# section 6: toss decision analysis
# -------------------------------------------------------

toss_decision = matches["toss_decision"].value_counts()
print("\ntoss decision breakdown:")
print(toss_decision)

# -------------------------------------------------------
# plotting - visual summary dashboard
# -------------------------------------------------------

fig = plt.figure(figsize=(20, 16))
fig.suptitle("IPL Data Analysis - Visual Summary", fontsize=16, fontweight="bold", y=0.98)

gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.65, wspace=0.4)

# plot 1: top 10 teams by win rate
ax1 = fig.add_subplot(gs[0, :])
sns.barplot(data=team_stats, x="team", y="win_rate", palette="Blues_d", ax=ax1)
ax1.set_title("top 10 ipl teams by win rate (%)")
ax1.set_xlabel("team")
ax1.set_ylabel("win rate (%)")
ax1.tick_params(axis="x", rotation=30)
ax1.set_xlabel("")
for bar in ax1.patches:
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.3,
        f"{bar.get_height():.1f}%",
        ha="center", va="bottom", fontsize=8
    )

# plot 2: top 10 run scorers
ax2 = fig.add_subplot(gs[1, 0])
sns.barplot(data=batsman_stats, x="total_runs", y="batter", palette="Oranges_d", ax=ax2, legend=False)
ax2.set_title("top 10 ipl run scorers (all seasons)")
ax2.set_xlabel("total runs")
ax2.set_ylabel("batter")

# plot 3: strike rate of top scorers
ax3 = fig.add_subplot(gs[1, 1])
sns.barplot(data=batsman_stats, x="strike_rate", y="batter", palette="Greens_d", ax=ax3, legend=False)
ax3.set_title("strike rate of top 10 scorers")
ax3.set_xlabel("strike rate")
ax3.set_ylabel("batter")

# plot 4: per-season runs for top 5 batsmen
ax4 = fig.add_subplot(gs[2, 0])
seasons_sorted = sorted(season_runs["season"].unique())
for batter in top5_batsmen:
    data = season_runs[season_runs["batter"] == batter].set_index("season").reindex(seasons_sorted)
    ax4.plot(seasons_sorted, data["runs"].values, marker="o", label=batter)
ax4.set_title("per-season runs - top 5 batsmen")
ax4.set_xlabel("season")
ax4.set_ylabel("runs")
ax4.legend(fontsize=7, loc="upper left")
ax4.tick_params(axis="x", rotation=45)

# plot 5: toss decision pie chart
ax5 = fig.add_subplot(gs[2, 1])
ax5.pie(
    toss_decision.values,
    labels=toss_decision.index,
    autopct="%1.1f%%",
    colors=["#4c72b0", "#dd8452"],
    startangle=90
)
ax5.set_title("toss decision - bat vs field")

plt.savefig("ipl_visual_summary.png", dpi=150, bbox_inches="tight")
print("\nvisual summary saved as ipl_visual_summary.png")
plt.show()

# -------------------------------------------------------
# short insights printed to console
# -------------------------------------------------------

print("\n--- key insights ---")
print(f"1. {team_stats.iloc[0]['team']} has the highest win rate at {team_stats.iloc[0]['win_rate']}%")
print(f"2. {batsman_stats.iloc[0]['batter']} is the all-time top scorer with {batsman_stats.iloc[0]['total_runs']} runs")
print(f"3. {batsman_stats.sort_values('strike_rate', ascending=False).iloc[0]['batter']} "
      f"has the best strike rate among top scorers at "
      f"{batsman_stats.sort_values('strike_rate', ascending=False).iloc[0]['strike_rate']}")
print(f"4. total seasons analyzed: {matches['season'].nunique()}")
print(f"5. total matches in dataset: {len(matches)}")