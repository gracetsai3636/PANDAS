# s1.py 統計各單位總營業

import os
import pandas as pd

# 讀取 sales.csv
sales = pd.read_csv("data/sales.csv")

# 依業務單位分組，計算銷售金額總和
total_sales = (
    sales.groupby("業務單位")
         .agg(總營業額=("銷售金額", "sum"))
         .reset_index()
)

# 建立 data 資料夾（若不存在）
os.makedirs("data_result", exist_ok=True)

# 輸出 Excel
with pd.ExcelWriter(
    "data_result/totalsales.xlsx",
    engine="openpyxl"
) as writer:
    total_sales.to_excel(
        writer,
        sheet_name="總營業額",
        index=False
    )

print("完成輸出：data/totalsales.xlsx")