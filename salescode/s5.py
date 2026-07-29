# s5.py 依業務單位統計數量及金額, 並將各業務單位明細各別存sheet

import pandas as pd
from openpyxl import load_workbook

# ==========================
# 讀取銷售資料
# ==========================
sales = pd.read_csv("salesdata/sales.csv", encoding="utf-8-sig")

# ==========================
# 開啟報表範本
# ==========================
wb = load_workbook("salesdata/業務分析報告表格.xlsx")

# 取得工作表
ws = wb["業務分析總表"]

# 修改工作表名稱
ws.title = "業務分析結果"

# ==========================
# 依業務單位分組
# ==========================
groups = sales.groupby("業務單位")

# 起始列：3、8、13、18……
start_row = 3
row_gap = 5

# ==========================
# 填入統計結果
# ==========================
for i, (dept, df) in enumerate(groups):

    row = start_row + i * row_gap

    # 計算合計
    total_amount = df["銷售金額"].sum()
    total_qty = df["銷售數量"].sum()

    # 只填入計算結果
    ws[f"C{row}"] = total_amount
    ws[f"D{row}"] = total_qty

    #=========================
    # 建立各業務單位工作表
    #=========================
    sheet_name = str(dept)[:31]   # Sheet名稱最多31字

    ws_dept = wb.create_sheet(title=sheet_name)

    # 寫入欄位名稱
    ws_dept.append(df.columns.tolist())

    # 寫入資料
    for record in df.itertuples(index=False):
        ws_dept.append(list(record))

# ==========================
# 儲存檔案
# ==========================
output_file = "sales_result/業務分析報告結果1.xlsx"
wb.save(output_file)

print(f"完成輸出：{output_file}")