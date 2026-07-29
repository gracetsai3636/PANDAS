# s7.py 在excel表格加上欄位及公式

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment

# 讀取 CSV (本題雖未使用資料，但依需求讀取)
sales = pd.read_csv("salesdata/sales.csv", encoding="utf-8-sig")

# 開啟 Excel 範本
wb = load_workbook("salesdata/業務分析報告表格.xlsx")
ws = wb["業務分析總表"]

# 各區塊起始列
rows = [3, 8, 13, 18]

for r in rows:
    # 標題
    ws[f"E{r-1}"] = "獎金金額"

    # 合併儲存格 (例如 E3:E4)
    ws.merge_cells(start_row=r, start_column=5,
                   end_row=r+1, end_column=5)

    # 寫入公式
    ws[f"E{r}"] = f"=C{r}*0.05+D{r}*1.5"

    # 置中
    ws[f"E{r}"].alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

# 儲存結果
output_file = "sales_result/業務分析獎金表格.xlsx"
wb.save(output_file)

print(f"完成輸出：{output_file}")