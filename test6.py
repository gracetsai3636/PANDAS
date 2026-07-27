# 不連資料庫, 直接用離線的資料合併檔案篩選資料
#- 用pasdas 
#    - 讀取nba/players.csv 稱為players
#    - 讀取nba/teams.csv  稱為teams
#    - players 和 teams 用欄位 teamid 做merge
#    - 挑選fullName 是 'Los Angeles Lakers' 的所有資料 存成 nba_data/Lakers_player.csv
#        - nba_data不存在就建立



import os
import pandas as pd

# 讀取 players.csv
players = pd.read_csv("nba/players.csv")

# 讀取 teams.csv
teams = pd.read_csv("nba/teams.csv")

# 使用 teamID 欄位做 merge
players_teams = pd.merge(
    players,
    teams,
    on="teamid", 
    how="inner"
)

# 挑選 fullName 為 Los Angeles Lakers 的所有資料
lakers_players = players_teams[
    players_teams["fullName"] == "Los Angeles Lakers"
]

# 建立 nba_data 資料夾（不存在就建立）
os.makedirs("nba_data", exist_ok=True)

# 存成 CSV
lakers_players.to_csv(
    "nba_data/Lakers_player.csv",
    index=False,
    encoding="utf-8-sig"
)

print("已完成輸出：nba_data/Lakers_player.csv")