# test12.py

import os
import pandas as pd

# 讀取 CSV
players = pd.read_csv("nba/players.csv")
summaries = pd.read_csv("nba/career_summaries.csv")
teams = pd.read_csv("nba/teams.csv")

# players 和 summaries 用 personId 做 merge
df = pd.merge(
    players,
    summaries,
    on="personId",
    how="inner"
)

# 再和 teams 用 teamId 做 merge
df = pd.merge(
    df,
    teams,
    on="teamId",
    how="inner"
)

# 建立 nba_data 資料夾
os.makedirs("nba_data", exist_ok=True)

# ===== Sheet1：各隊統計結果 =====
team_summary = df.groupby(
    ["teamId", "fullName"]
).agg(
    ppg_over_20=("ppg", lambda x: (x >= 20).sum()),
    rpg_over_5=("rpg", lambda x: (x >= 5).sum()),
    apg_over_3=("apg", lambda x: (x >= 3).sum())
).reset_index()

# ===== Sheet2：得分超過20的選手 =====
ppg20 = (
    df[df["ppg"] >= 20]
    [["fullName", "firstName", "lastName", "ppg"]]
    .sort_values("fullName")
)

# ===== Sheet3：籃板超過5的選手 =====
rpg5 = (
    df[df["rpg"] >= 5]
    [["fullName", "firstName", "lastName", "rpg"]]
    .sort_values("fullName")
)

# ===== Sheet4：助攻超過3的選手 =====
apg3 = (
    df[df["apg"] >= 3]
    [["fullName", "firstName", "lastName", "apg"]]
    .sort_values("fullName")
)

# 輸出 Excel（使用 openpyxl）
with pd.ExcelWriter(
    "nba_data/球隊整理結果.xlsx",
    engine="openpyxl"
) as writer:

    team_summary.to_excel(
        writer,
        sheet_name="各隊統計結果",
        index=False
    )

    ppg20.to_excel(
        writer,
        sheet_name="得分超過20的選手",
        index=False
    )

    rpg5.to_excel(
        writer,
        sheet_name="籃板超過5的選手",
        index=False
    )

    apg3.to_excel(
        writer,
        sheet_name="籃板超過3的選手",
        index=False
    )

print("完成輸出：nba_data/球隊整理結果.xlsx")