# test12.py

import os
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill

# 建立資料夾
os.makedirs("nba_data", exist_ok=True)

# 讀取 CSV
players = pd.read_csv("nba/players.csv")
summaries = pd.read_csv("nba/career_summaries.csv")
teams = pd.read_csv("nba/teams.csv")

# players 和 summaries 用 personId 做 merge
df = pd.merge(players, summaries, on="personId")

# 再和 teams 用 teamId 做 merge
df = pd.merge(df, teams, on="teamId")

#==================================================
# Sheet1：各隊統計結果
#==================================================

team_summary = df.groupby(["teamId", "fullName"]).agg(
    firstName=("firstName", "first"),
    lastName=("lastName", "first"),
    ppg_over_20=("ppg", lambda x: (x >= 20).sum()),
    rpg_over_5=("rpg", lambda x: (x >= 5).sum()),
    apg_over_3=("apg", lambda x: (x >= 3).sum())
).reset_index()

team_summary = team_summary[
    [
        "fullName",
        "firstName",
        "lastName",
        "ppg_over_20",
        "rpg_over_5",
        "apg_over_3"
    ]
]

#==================================================
# Sheet2：得分超過20的選手
#==================================================

ppg20 = (
    df[df["ppg"] >= 20]
    [["fullName", "firstName", "lastName", "ppg"]]
    .sort_values("fullName")
)

#==================================================
# Sheet3：籃板超過5的選手
#==================================================

rpg5 = (
    df[df["rpg"] >= 5]
    [["fullName", "firstName", "lastName", "rpg"]]
    .sort_values("fullName")
)

#==================================================
# Sheet4：助攻超過3的選手
#==================================================

apg3 = (
    df[df["apg"] >= 3]
    [["fullName", "firstName", "lastName", "apg"]]
    .sort_values("fullName")
)

#==================================================
# 寫入 Excel
#==================================================

excel_file = "nba_data/球隊整理結果1.xlsx"

with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:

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
        sheet_name="助攻超過3的選手",
        index=False
    )

#==================================================
# openpyxl 標示底色
#==================================================

wb = load_workbook(excel_file)
ws = wb["各隊統計結果"]

# 底色
red_fill = PatternFill(fill_type="solid", fgColor="FF9999")
green_fill = PatternFill(fill_type="solid", fgColor="99FF99")
orange_fill = PatternFill(fill_type="solid", fgColor="FFCC99")

# 第2列開始為資料
for row in range(2, ws.max_row + 1):

    # D欄：ppg_over_20
    if ws[f"D{row}"].value > 3:
        ws[f"D{row}"].fill = red_fill

    # E欄：rpg_over_5
    if ws[f"E{row}"].value > 3:
        ws[f"E{row}"].fill = green_fill

    # F欄：apg_over_3
    if ws[f"F{row}"].value > 3:
        ws[f"F{row}"].fill = orange_fill

wb.save(excel_file)

print("完成輸出：", excel_file)