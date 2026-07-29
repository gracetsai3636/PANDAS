# s4.py 讀csv檔 統計後將總銷售額填入另一個excel表格 再另存新檔

import pandas as pd
from openpyxl import load_workbook

# 讀取銷售資料
sales = pd.read_csv("salesdata/sales.csv", encoding="utf-8-sig")

# 開啟 Excel 範本
wb = load_workbook("salesdata/業務分析報告表格.xlsx")
ws = wb["業務分析總表"]

# 篩選「業務1」
sales_dept = sales[sales["業務單位"] == "業務1"]

# 計算總額
total_amount = sales_dept["銷售金額"].sum()
total_qty = sales_dept["銷售數量"].sum()

# 寫入報表
ws["C3"] = total_amount
ws["D3"] = total_qty

# 另存新檔
output_file = "sales_result/業務分析報告結果.xlsx"
wb.save(output_file)

print(f"完成輸出：{output_file}")