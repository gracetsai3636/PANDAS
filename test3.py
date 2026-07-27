#    - 二張表用teamID 做join
#     - 搜尋 fullName 是 'Los Angeles Lakers' 所有球員的資料
#     - 把最後結果存成 nba/lakers_players.csv
#      - nba資料夾不存在就建立

import os
import mysql.connector
import pandas as pd

# 建立 MySQL 連線
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678",
    database="nba"
)

# players 與 teams 用 teamID 做 JOIN，查詢 Lakers 球員
sql = """
SELECT p.*
FROM players AS p
JOIN teams AS t
ON p.teamID = t.teamID
WHERE t.fullName = 'Los Angeles Lakers';
"""

# 讀取資料
df = pd.read_sql_query(sql, conn)

# 建立 nba 資料夾（若不存在）
os.makedirs("nba", exist_ok=True)

# 儲存成 CSV
df.to_csv("nba/lakers_players.csv", index=False, encoding="utf-8-sig")

print("已成功儲存：nba/lakers_players.csv")

# 關閉連線
conn.close()