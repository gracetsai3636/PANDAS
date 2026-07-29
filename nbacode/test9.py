#test9
import os
import pandas as pd

# 讀取 CSV
players = pd.read_csv("nba/players.csv")
summaries = pd.read_csv("nba/career_summaries.csv")

# 使用 personId 做 merge
df = pd.merge(
    players,
    summaries,
    on="personId",
    how="inner"
)

# 篩選條件
selection = df[
    (df["ppg"] >= 20) &
    (df["rpg"] >= 5) &
    (df["apg"] >= 3)
]

# 依 ppg、rpg、apg 由高到低排序
selection = selection.sort_values(
    by=["ppg", "rpg", "apg"],
    ascending=[False, False, False]
)

# 調整欄位順序
first_cols = ["firstName", "lastName", "ppg", "rpg", "apg"]

other_cols = [
    col for col in selection.columns
    if col not in first_cols
]

selection = selection[
    first_cols + other_cols
]

# 建立 nba_data 資料夾
os.makedirs("nba_data", exist_ok=True)

# 輸出 CSV
selection.to_csv(
    "nba_data/selection.csv",
    index=False,
    encoding="utf-8-sig"
)

print("完成輸出：nba_data/selection.csv")