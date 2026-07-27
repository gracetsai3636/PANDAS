import os
import pandas as pd

# 讀取 CSV
players = pd.read_csv("nba/players.csv")
summaries = pd.read_csv("nba/career_summaries.csv")

# 使用 personId 做 merge
players_summaries = pd.merge(
    players,
    summaries,
    on="personId",
    how="inner"
)

# ppg 由高到低排序，取前10名
top10 = players_summaries.sort_values(
    by="ppg",
    ascending=False
).head(10)

# 調整欄位順序，firstName、lastName、ppg 放前三欄
cols = list(top10.columns)

# 移除要提前的欄位
for col in ["firstName", "lastName", "ppg"]:
    cols.remove(col)

# 重新排列
top10 = top10[
    ["firstName", "lastName", "ppg"] + cols
]

# 建立資料夾
os.makedirs("nba_data", exist_ok=True)

# 儲存 CSV
top10.to_csv(
    "nba_data/nba_ppgtop10.csv",
    index=False,
    encoding="utf-8-sig"
)

print("完成輸出：nba_data/nba_ppgtop10.csv")