import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill

# 讀取CSV
sales = pd.read_csv("salesdata/sales.csv", encoding="utf-8-sig")

# 建立Workbook
wb = Workbook()

#==========================
# 建立總營業額 Sheet
#==========================
ws = wb.active
ws.title = "總營業額"

# 分組加總
total_sales = (
    sales.groupby("業務單位", as_index=False)["銷售金額"]
         .sum()
         .rename(columns={"銷售金額":"總營業額"})
)

# 寫入標題
ws.append(list(total_sales.columns))

# 顏色
red_fill = PatternFill(fill_type="solid", fgColor="FF9999")
gray_fill = PatternFill(fill_type="solid", fgColor="D9D9D9")

# 寫入資料
for row in total_sales.itertuples(index=False):
    ws.append(row)

    cell = ws.cell(row=ws.max_row, column=2)

    if row.總營業額 > 20000000:
        cell.fill = red_fill
    else:
        cell.fill = gray_fill

#==========================
# 建立各業務單位 Sheet
#==========================
for dept, df in sales.groupby("業務單位"):

    # Sheet名稱最多31個字元
    sheet_name = str(dept)[:31]

    ws_dept = wb.create_sheet(title=sheet_name)

    # 寫入欄位名稱
    ws_dept.append(df.columns.tolist())

    # 寫入資料
    for row in df.itertuples(index=False):
        ws_dept.append(list(row))

# 儲存Excel
wb.save("sales_result/totalsales2.xlsx")

print("完成輸出 sales_result/totalsales2.xlsx")