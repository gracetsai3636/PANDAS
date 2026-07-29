
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import calendar


#====================================
# 讀取服務資料
#====================================

service_file = "薪資計算/data/服務紀錄總表.xlsx"

df = pd.read_excel(service_file)


# 只保留指定服務狀態

df = df[
    df["服務狀態"].isin(
        [
            "已簽退",
            "服務未遇(新制)"
        ]
    )
].copy()


# 日期格式

df["排班日期"] = pd.to_datetime(
    df["排班日期"]
)


# 排班時間排序用

df["排班時間"] = df["排班時間"].astype(str)



#====================================
# 讀取員工設定
#====================================

setting_file = (
    "薪資計算/setting/好寶寶系統設定.xlsx"
)


employee = pd.read_excel(
    setting_file,
    sheet_name="員工總表"
)


# 保母姓名 → 上班類型

work_type = dict(
    zip(
        employee["員工"],
        employee["上班類型"]
    )
)



#====================================
# 建立Workbook
#====================================

wb = Workbook()

wb.remove(
    wb.active
)



#====================================
# 計算轉場次數
#====================================

def count_transfer(address_list):

    """
    計算地址變化次數

    A B C =2
    A A C =1
    A B A =2
    """

    count = 0


    for i in range(1,len(address_list)):

        if address_list[i] != address_list[i-1]:

            count += 1


    return count



#====================================
# 建立結果
#====================================

caregivers = sorted(
    df["保母姓名"]
    .dropna()
    .unique()
)



for caregiver in caregivers:


    #-------------------------------
    # 該保母資料
    #-------------------------------

    temp = df[
        df["保母姓名"] == caregiver
    ].copy()



    #===============================
    # 建立 row sheet
    #===============================


    raw = temp[
        [
            "保母姓名",
            "排班日期",
            "排班時間",
            "居住地址"
        ]
    ].sort_values(
        [
            "排班日期",
            "排班時間"
        ]
    )



    raw_sheet = (
        caregiver[:25]
        +
        "_row"
    )


    ws = wb.create_sheet(
        raw_sheet
    )


    ws.append(
        raw.columns.tolist()
    )


    for row in raw.itertuples(index=False):

        ws.append(
            list(row)
        )



    #===============================
    # result sheet
    #===============================


    year = temp[
        "排班日期"
    ].dt.year.iloc[0]


    month = temp[
        "排班日期"
    ].dt.month.iloc[0]


    days = calendar.monthrange(
        year,
        month
    )[1]


    dates = pd.date_range(
        f"{year}-{month:02d}-01",
        f"{year}-{month:02d}-{days}"
    )


    result = pd.DataFrame(
        {
            "日期":dates,
            "平日轉場":0,
            "假日轉場":0
        }
    )



    # 取得上班類型

    type_value = work_type.get(
        caregiver,
        1
    )



    #===============================
    # 每日計算
    #===============================

    for idx,row in result.iterrows():


        current_date = row["日期"]


        daily = temp[
            temp["排班日期"] == current_date
        ].copy()



        if len(daily)==0:

            continue



        # 排班時間排序

        daily = daily.sort_values(
            "排班時間"
        )


        address_list = (
            daily["居住地址"]
            .tolist()
        )


        transfer_count = count_transfer(
            address_list
        )



        weekday = current_date.weekday()

        # 星期一~五
        if weekday <=4:


            # 上班類型1、2
            if type_value in [1,2]:

                result.loc[
                    idx,
                    "平日轉場"
                ] = transfer_count



        # 星期六日

        else:


            if type_value ==1:

                result.loc[
                    idx,
                    "假日轉場"
                ] = transfer_count



    #===============================
    # 寫入result sheet
    #===============================


    result_sheet = (
        caregiver[:25]
        +
        "_result"
    )


    ws2 = wb.create_sheet(
        result_sheet
    )


    ws2.append(
        result.columns.tolist()
    )


    for row in result.itertuples(index=False):

        ws2.append(
            list(row)
        )



#====================================
# Excel格式
#====================================

for ws in wb.worksheets:


    for cell in ws[1]:

        cell.font = Font(
            bold=True
        )

        cell.fill = PatternFill(
            "solid",
            fgColor="D9EAF7"
        )

        cell.alignment = Alignment(
            horizontal="center"
        )



    for col in ws.columns:

        length = max(
            len(str(c.value))
            if c.value else 0
            for c in col
        )

        ws.column_dimensions[
            col[0].column_letter
        ].width = length + 3



#====================================
# 輸出
#====================================

output = (
    "薪資計算/data/轉場計算.xlsx"
)


wb.save(output)


print(
    "完成:",
    output
)