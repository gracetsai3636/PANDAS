# s1-1.py 統計各單位總營業後加顏色

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill

# 讀取 CSV
sales = pd.read_csv("data/sales.csv", encoding="utf-8-sig")

# 依業務單位分組，計算銷售金額總和
total_sales = (
    sales.groupby("業務單位", as_index=False)["銷售金額"]
    .sum()
    .rename(columns={"銷售金額": "總營業額"})
)

# 建立 Excel 活頁簿
wb = Workbook()
ws = wb.active
ws.title = "總營業額"

# 寫入標題
ws.append(["業務單位", "總營業額"])

# 定義填滿顏色
red_fill = PatternFill(fill_type="solid", fgColor="FF9999")   # 紅色
gray_fill = PatternFill(fill_type="solid", fgColor="D9D9D9")  # 灰色

# 寫入資料並設定底色
for row in total_sales.itertuples(index=False):
    ws.append(row)

    current_row = ws.max_row
    total = row.總營業額

    # 針對總營業額欄位上色 (第2欄)
    cell = ws.cell(row=current_row, column=2)

    if total > 20000000:
        cell.fill = red_fill
    else:
        cell.fill = gray_fill

# 儲存 Excel
wb.save("data_result/totalsales1.xlsx")

print("已完成輸出：data_result/totalsales1.xlsx")