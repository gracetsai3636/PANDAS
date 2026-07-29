#- 用pasdas讀取 players and teams
#    - 二張表用teamID 做join
#    - 二張表欄位全部保留
#    - 搜尋 confName 是 'West' 所有球員的資料 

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

# 查詢西區 (West) 所有球員資料，包含 confName
sql = """
SELECT p.*, t.confName
FROM players AS p
JOIN teams AS t
ON p.teamID = t.teamID
WHERE t.confName = 'West';
"""

# 讀取資料
df = pd.read_sql_query(sql, conn)

# 建立 nba 資料夾（若不存在）
os.makedirs("nba", exist_ok=True)

# 儲存成 CSV
df.to_csv("nba/West.csv", index=False, encoding="utf-8-sig")

print("已成功儲存：nba/West.csv")

# 關閉連線
conn.close()