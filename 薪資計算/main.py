import pandas as pd

from openpyxl import Workbook


from raw_sheet import create_raw_sheet

from result_sheet import create_result_sheet

from salary_rules import apply_salary_rule

from excel_writer import save_excel



#================================
# 1.讀取服務資料
#================================

service = pd.read_excel(
    "薪資計算/data/服務紀錄總表.xlsx"
)



# 篩選服務狀態

service = service[
    service["服務狀態"].isin(
        [
            "已簽退",
            "服務未遇(新制)"
        ]
    )
].copy()



service["排班日期"] = pd.to_datetime(
    service["排班日期"]
)


service["服務時間長度(分)"] = pd.to_numeric(
    service["服務時間長度(分)"],
    errors="coerce"
).fillna(0)



#================================
# 2.讀取員工薪資類型
#================================


employee = pd.read_excel(
    "薪資計算/setting/好寶寶系統設定.xlsx",
    sheet_name="員工總表"
)



salary_type = dict(
    zip(
        employee["員工"],
        employee["上班類型"]
    )
)



#================================
# 3.保母清單
#================================


caregivers = sorted(
    service["保母姓名"]
    .dropna()
    .unique()
)



#================================
# 4.建立Excel
#================================


wb = Workbook()


# 移除預設Sheet

wb.remove(
    wb.active
)



#================================
# 5.建立Raw
#================================


wb = create_raw_sheet(
    wb,
    service,
    caregivers
)



#================================
# 6.建立Result
#================================


wb = create_result_sheet(
    wb,
    service,
    caregivers
)


#================================
# 6.5 重新排列Sheet
#================================
new_order = []

for caregiver in caregivers:
    raw_name = caregiver[:25] + "_raw"
    result_name = caregiver[:25] + "_result"

    if raw_name in wb.sheetnames:
        new_order.append(wb[raw_name])

    if result_name in wb.sheetnames:
        new_order.append(wb[result_name])

wb._sheets = new_order


#================================
# 7.套用薪資計算
#================================


for caregiver in caregivers:


    stype = salary_type.get(
        caregiver,
        1
    )


    sheet_name = (
        caregiver[:25]
        +
        "_result"
    )


    ws = wb[sheet_name]


    # 讀回result資料

    data = list(
        ws.values
    )


    result = pd.DataFrame(
        data[1:],
        columns=data[0]
    )


    # 套薪資規則

    salary_result = apply_salary_rule(
        result,
        int(stype)
    )


    # 更新欄位

    for col in salary_result.columns:

        result[col] = salary_result[col]


    # 清空Sheet

    ws.delete_rows(
        1,
        ws.max_row
    )


    # 寫回

    ws.append(
        result.columns.tolist()
    )


    for row in result.itertuples(
        index=False
    ):

        ws.append(
            list(row)
        )



#================================
# 8.輸出
#================================


save_excel(
    wb,
    "薪資計算/data/工時計算1.xlsx"
)