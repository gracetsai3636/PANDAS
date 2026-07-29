# 搜尋teamID 是1610612747

import mysql.connector
import pandas as pd

# 建立 MySQL 連線
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678",
    database="nba"
)

# 查詢 teamID = 1610612747 的球員資料
sql = """
SELECT *
FROM players
WHERE teamID = 1610612747;
"""

# 讀取資料到 DataFrame
df = pd.read_sql_query(sql, conn)

# 顯示查詢結果
print(df)

# 關閉連線
conn.close()