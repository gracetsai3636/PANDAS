# s3.py 讀取excel檔多個sheet 合併成一個檔案

import pandas as pd

# Excel 檔案路徑
file_path = "sales_result/totalsales2.xlsx"

# 讀取 Excel 所有 Sheet 名稱
excel = pd.ExcelFile(file_path)

# 讀取 Sheet2~Sheet5 (索引1~4)
df_list = []

for sheet in excel.sheet_names[1:5]:
    df = pd.read_excel(file_path, sheet_name=sheet)
    df_list.append(df)

# 合併所有資料
sales_detail = pd.concat(df_list, ignore_index=True)

# 輸出成新的 Excel
output_file = "sales_result/salesdetail.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    sales_detail.to_excel(
        writer,
        sheet_name="業務明細資料",
        index=False
    )

print("完成輸出：", output_file)