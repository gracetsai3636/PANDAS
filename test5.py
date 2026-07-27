#- 用pasdas讀取 
#    - 讀取players全部資料 存成nba/players.csv
#    - 讀取teams全部資料 存成nba/teams.csv 
#    - 讀取career_summaries全部資料 存成nba/career_summaries.csv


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

# 建立 nba 資料夾（若不存在）
os.makedirs("nba", exist_ok=True)

# 讀取 players 資料表並存成 CSV
players = pd.read_sql_query("SELECT * FROM players;", conn)
players.to_csv("nba/players.csv", index=False, encoding="utf-8-sig")

# 讀取 teams 資料表並存成 CSV
teams = pd.read_sql_query("SELECT * FROM teams;", conn)
teams.to_csv("nba/teams.csv", index=False, encoding="utf-8-sig")

# 讀取 career_summaries 資料表並存成 CSV
career_summaries = pd.read_sql_query("SELECT * FROM career_summaries;", conn)
career_summaries.to_csv("nba/career_summaries.csv", index=False, encoding="utf-8-sig")

print("已成功匯出：")
print("nba/players.csv")
print("nba/teams.csv")
print("nba/career_summaries.csv")

# 關閉連線
conn.close()