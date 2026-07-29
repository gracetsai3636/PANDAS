# s6.py 依年月統計分sheet 用業務單位加總金額及數量 

import pandas as pd
from openpyxl import load_workbook
from copy import copy

#=========================
# 讀取資料
#=========================
sales = pd.read_csv("salesdata/sales.csv", encoding="utf-8-sig")

# 日期格式
sales["銷售日期"] = pd.to_datetime(sales["銷售日期"])

# 篩選2013年
sales = sales[sales["銷售日期"].dt.year == 2013]

# 新增銷售年月欄位
sales["銷售年月"] = sales["銷售日期"].dt.strftime("%Y%m")

#=========================
# 開啟範本
#=========================
wb = load_workbook("salesdata/業務分析報告表格.xlsx")

# 範本Sheet
template = wb["業務分析總表"]

#=========================
# 建立全年總表
#=========================
year_sheet = wb.copy_worksheet(template)
year_sheet.title = "2013年業務分析結果"

start_row = 3
row_gap = 5

groups = sales.groupby("業務單位")

for i, (dept, df) in enumerate(groups):

    row = start_row + i * row_gap

    year_sheet[f"C{row}"] = df["銷售金額"].sum()
    year_sheet[f"D{row}"] = df["銷售數量"].sum()

#=========================
# 建立各月份Sheet
#=========================
for ym, month_df in sales.groupby("銷售年月"):

    ws = wb.copy_worksheet(template)
    ws.title = f"{ym}業務分析結果"

    groups = month_df.groupby("業務單位")

    for i, (dept, df) in enumerate(groups):

        row = start_row + i * row_gap

        ws[f"C{row}"] = df["銷售金額"].sum()
        ws[f"D{row}"] = df["銷售數量"].sum()

#=========================
# 刪除原始範本Sheet
#=========================
del wb["業務分析總表"]

#=========================
# 建立各業務單位Sheet
#=========================
for dept, df in sales.groupby("業務單位"):

    ws = wb.create_sheet(title=str(dept)[:31])

    # 欄位
    ws.append(df.columns.tolist())

    # 明細
    for row in df.itertuples(index=False):
        ws.append(list(row))

#=========================
# 儲存
#=========================
output = "sales_result/業務分析報告結果2013年.xlsx"
wb.save(output)

print("完成輸出：", output)