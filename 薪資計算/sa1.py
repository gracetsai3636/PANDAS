# sa1.py 依照服務紀錄總表產生員工名冊

import pandas as pd
import random
from datetime import datetime, timedelta
from openpyxl import Workbook

#=========================
# 讀取服務記錄總表
#=========================
df = pd.read_excel("薪資計算/data/服務紀錄總表.xlsx")

#=========================
# 取得唯一保母姓名
#=========================
employees = (
    df["保母姓名"]
    .dropna()
    .drop_duplicates()
    .sort_values()
    .reset_index(drop=True)
)

#=========================
# 隨機資料
#=========================
titles = [
    "保母",
    "資深保母",
    "主任保母",
    "照護員",
    "居家服務員"
]

def random_birthday():
    start = datetime(1970, 1, 1)
    end = datetime(1998, 12, 31)
    d = start + timedelta(days=random.randint(0, (end-start).days))
    return d.strftime("%Y/%m/%d")

def random_hireday():
    start = datetime(2018, 1, 1)
    end = datetime(2024, 12, 31)
    d = start + timedelta(days=random.randint(0, (end-start).days))
    return d.strftime("%Y/%m/%d")

def random_id():
    letters = "ABCDEFGHJKLMNPQRSTUVXYWZ"
    return (
        random.choice(letters)
        + str(random.randint(1, 2))
        + "".join(str(random.randint(0, 9)) for _ in range(8))
    )

#=========================
# 建立員工名冊
#=========================
employee_df = pd.DataFrame({
    "序號": range(1, len(employees)+1),
    "員工": employees,
    "員工編號": [f"E{1001+i}" for i in range(len(employees))],
    "出生日期": [random_birthday() for _ in employees],
    "身份證字號": [random_id() for _ in employees],
    "到職日": [random_hireday() for _ in employees],
    "職稱": [random.choice(titles) for _ in employees],
    "上班類型": [random.choice([1,2]) for _ in employees]
})

#=========================
# 建立Excel
#=========================
wb = Workbook()
ws = wb.active
ws.title = "員工名冊"

# 欄位名稱
ws.append(employee_df.columns.tolist())

# 寫入資料
for row in employee_df.itertuples(index=False):
    ws.append(list(row))

#=========================
# 儲存
#=========================
output = "薪資計算/data/員工名冊.xlsx"
wb.save(output)

print("完成輸出：", output)