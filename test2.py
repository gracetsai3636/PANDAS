#- 用pasdas讀取 players and teams
#    - 二張表用teamID 做join
#    - 搜尋 fullName 是 'Los Angeles Lakers' 所有球員的資料

import mysql.connector
import pandas as pd

# 建立 MySQL 連線
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678",
    database="nba"
)

# players 與 teams 用 teamID 做 JOIN
sql = """
SELECT p.*
FROM players AS p
JOIN teams AS t
ON p.teamID = t.teamID
WHERE t.fullName = 'Los Angeles Lakers';
"""

# 讀取查詢結果
df = pd.read_sql_query(sql, conn)

# 顯示所有 Lakers 球員資料
print(df)

# 關閉連線
conn.close()