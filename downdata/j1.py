# 先將json檔案轉成正常中文json檔

import pandas as pd
import json

# 讀取 JSON
with open("downdata/路外停車資訊.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# 轉成 DataFrame (依題目要求使用 pandas)
df = pd.DataFrame(data)

# 如果需要可以查看前幾筆資料
print(df.head())

# 轉回 List[dict]
result = df.to_dict(orient="records")

# 存成正常中文的 JSON
with open("downdata/路外停車資訊轉換後.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=4)

print("完成轉換：downdata/路外停車資訊轉換後.json")