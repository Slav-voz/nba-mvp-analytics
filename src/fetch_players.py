from nba_api.stats.endpoints import playercareerstats
import pandas as pd
import matplotlib.pyplot as plt



players = {
    "Nikola Jokic": 203999,
    "Shai Gilgeous-Alexander": 1628983,
    "Luka Doncic": 1629029,
    "Victor Wembanyama": 1641705,
}

my_list  = []

for name, player_id in players.items():
    stats = playercareerstats.PlayerCareerStats(player_id=player_id)
    df = stats.get_data_frames()[0]
    df["PLAYER"] = name
    print(name)
    my_list.append(df)
combined_df = pd.concat(my_list)
combined_df.to_csv("data/mvp_stats.csv", index=False)

df = pd.read_csv("data/mvp_stats.csv")
print(df.head())
print(df.columns)
print(df.dtypes)

df["PTS_PER_GAME"] = df["PTS"] / df["GP"]
avg_pts = df.groupby("PLAYER")["PTS_PER_GAME"].mean().sort_values(ascending=False)
print("\nAverage Points Per Game:")
print(avg_pts)

df["REB_PER_GAME"] = df["REB"] / df["GP"]
avg_reb = df.groupby("PLAYER")["REB_PER_GAME"].mean().sort_values(ascending=False)
print("\nAverage Rebounds Per Game:")
print(avg_reb)

df["AST_PER_GAME"] = df["AST"] / df["GP"]
avg_ast = df.groupby("PLAYER")["AST_PER_GAME"].mean().sort_values(ascending=False)
print("\nAverage Assists Per Game:")
print(avg_ast)

df["STL_PER_GAME"] = df["STL"] / df["GP"]
avg_stl = df.groupby("PLAYER")["STL_PER_GAME"].mean().sort_values(ascending=False)
print("\nAverage Steals Per Game:")
print(avg_stl)

df["BLK_PER_GAME"] = df["BLK"] / df["GP"]
avg_blk = df.groupby("PLAYER")["BLK_PER_GAME"].mean().sort_values(ascending=False)
print("\nAverage Blocks Per Game:")
print(avg_blk)

colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"]

avg_pts.plot(kind="bar", title="Average Points Per Game", color=colors, figsize=(10,6), edgecolor="black")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Points Per Game")
plt.xlabel("")

for i, val in enumerate(avg_pts):
    plt.text(i, val + 0.2, f"{val:.1f}", ha="center", fontsize=11, fontweight="bold")

plt.tight_layout()
plt.savefig("visuals/points_per_game.png")
plt.close()

avg_reb.plot(kind="bar", title="Average Rebounds Per Game", color=colors, figsize=(10,6), edgecolor="black")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Rebounds Per Game")
plt.xlabel("")

for i, val in enumerate(avg_reb):
    plt.text(i, val + 0.1, f"{val:.1f}", ha="center", fontsize=11, fontweight="bold")
    
plt.tight_layout()
plt.savefig("visuals/rebounds_per_game.png")
plt.close()

avg_ast.plot(kind="bar", title="Average Assists Per Game", color=colors, figsize=(10,6), edgecolor="black")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Assists Per Game")
plt.xlabel("")

for i, val in enumerate(avg_ast):
    plt.text(i, val + 0.1, f"{val:.1f}", ha="center", fontsize=11, fontweight="bold")
    
plt.tight_layout()
plt.savefig("visuals/assists_per_game.png")
plt.close()

avg_stl.plot(kind="bar", title="Average Steals Per Game", color=colors, figsize=(10,6), edgecolor="black")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Steals Per Game")
plt.xlabel("")

for i, val in enumerate(avg_stl):
    plt.text(i, val + 0.015, f"{val:.1f}", ha="center", fontsize=11, fontweight="bold")
    
plt.tight_layout()
plt.savefig("visuals/steals_per_game.png")
plt.close()

avg_blk.plot(kind="bar", title="Average Blocks Per Game", color=colors, figsize=(10,6), edgecolor="black")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Blocks Per Game")
plt.xlabel("")

for i, val in enumerate(avg_blk):
    plt.text(i, val + 0.05, f"{val:.1f}", ha="center", fontsize=11, fontweight="bold")
    
plt.tight_layout()
plt.savefig("visuals/blocks_per_game.png")
plt.close()

