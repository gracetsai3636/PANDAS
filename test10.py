#test10.py

import os
import pandas as pd

# 讀取 CSV
players = pd.read_csv("nba/players.csv")
summaries = pd.read_csv("nba/career_summaries.csv")
teams = pd.read_csv("nba/teams.csv")

# players 和 summaries 用 personId merge
player_summary = pd.merge(
    players,
    summaries,
    on="personId",
    how="inner"
)

# 再和 teams 用 teamId merge
player_team = pd.merge(
    player_summary,
    teams,
    on="teamId",
    how="inner"
)

# 依 teamId 分組，每組挑選 ppg >= 20
result = player_team.groupby("teamId").apply(
    lambda x: x[x["ppg"] >= 20]
).reset_index(drop=True)

# 只保留指定欄位
result = result[
    [
        "fullName",
        "firstName",
        "lastName",
        "ppg"
    ]
]

# 建立資料夾
os.makedirs("nba_data", exist_ok=True)

# 輸出 CSV
result.to_csv(
    "nba_data/ppg_over_20.csv",
    index=False,
    encoding="utf-8-sig"
)

print("完成輸出：nba_data/ppg_over_20.csv")


