# 列出前10筆資料

import mysql.connector
import pandas as pd

# 建立 MySQL 連線
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678",
    database="nba"
)

# 查詢 players 資料表前 10 筆
sql = "SELECT * FROM players LIMIT 10;"
df = pd.read_sql(sql, conn)

# 顯示前 10 筆資料
print(df)

# 關閉連線
conn.close()