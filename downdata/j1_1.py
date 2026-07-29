# 再將正常中文json檔轉成excel檔

import pandas as pd

# 讀取 JSON
df = pd.read_json(
    "downdata/路外停車資訊轉換後.json",
    encoding="utf-8"
)

# 輸出 Excel
df.to_excel(
    "downdata/路外停車資訊轉換後.xlsx",
    index=False,
    engine="openpyxl"
)

print("完成輸出：downdata/路外停車資訊轉換後.xlsx")