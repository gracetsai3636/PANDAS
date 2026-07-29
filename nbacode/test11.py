# test11.py

import os
import pandas as pd

# 讀取 CSV
players = pd.read_csv("nba/players.csv")
summaries = pd.read_csv("nba/career_summaries.csv")
teams = pd.read_csv("nba/teams.csv")

# players 和 summaries 用 personId 做 merge
player_summary = pd.merge(
    players,
    summaries,
    on="personId",
    how="inner"
)

# 再和 teams 用 teamId 做 merge
player_team = pd.merge(
    player_summary,
    teams,
    on="teamId",
    how="inner"
)

# 依 teamId 分組，計算各項條件人數
result = player_team.groupby(
    ["teamId", "fullName"]
).agg(
    ppg_over_20=("ppg", lambda x: (x >= 20).sum()),
    rpg_over_5=("rpg", lambda x: (x >= 5).sum()),
    apg_over_3=("apg", lambda x: (x >= 3).sum())
).reset_index()

# 建立資料夾
os.makedirs("nba_data", exist_ok=True)

# 輸出 CSV
result.to_csv(
    "nba_data/各隊統計結果.csv",
    index=False,
    encoding="utf-8-sig"
)

print("完成輸出：nba_data/各隊統計結果.csv")