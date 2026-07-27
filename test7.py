
import os
import pandas as pd

# 讀取 CSV
players = pd.read_csv("nba_1/players.csv")
teams = pd.read_csv("nba_1/teams.csv")

# players.team_num 對 teams.team_id 做 merge
players_teams = pd.merge(
    players,
    teams,
    left_on="team_num",
    right_on="team_id",
    how="inner"
)

# 挑選 fullName 是 Los Angeles Lakers 的資料
lakers_players = players_teams[
    players_teams["fullName"] == "Los Angeles Lakers"
]

# 建立 nba_data 資料夾（不存在就建立）
os.makedirs("nba_data", exist_ok=True)

# 存成 CSV
lakers_players.to_csv(
    "nba_data/Lakers_player1.csv",
    index=False,
    encoding="utf-8-sig"
)

print("完成輸出：nba_data/Lakers_player1.csv")