# 用rank排序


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

# 使用 rank 依 ppg 高低排序
df["rank"] = df["ppg"].rank(
    method="min",
    ascending=False
)

# 取 rank 前十名球員
top10 = df[df["rank"] <= 10]

# 依 ppg 排序
top10 = top10.sort_values(
    by="ppg",
    ascending=False
)

# firstName、lastName、ppg 放前三欄
cols = list(top10.columns)

for col in ["firstName", "lastName", "ppg"]:
    cols.remove(col)

top10 = top10[
    ["firstName", "lastName", "ppg"] + cols
]

# 建立資料夾
os.makedirs("nba_data", exist_ok=True)

# 存成 CSV
top10.to_csv(
    "nba_data/nba_ppg10.csv",
    index=False,
    encoding="utf-8-sig"
)

print("完成輸出：nba_data/nba_ppgtop10.csv")