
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


service["排班時間長度(分)"] = pd.to_numeric(
    service["排班時間長度(分)"],
    errors="coerce"
).fillna(0)



#================================
# 2.讀取員工薪資類型
#================================


employee = pd.read_excel(
    "設定/好寶寶系統設定.xlsx",
    sheet_name="員工總表"
)



salary_type = dict(
    zip(
        employee["員工"],
        employee["薪資計算類型"]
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


def create_result_sheet(wb, service, caregivers):
    """
    建立每位保母 result 工作表

    欄位:
    日期
    排班總時數
    平日標準
    平日加班9-10
    平日加班11-12
    休假日前２
    休假日加班3-8
    休假日加班9-12
    """

    for caregiver in caregivers:

        #=========================
        # 取得該保母資料
        #=========================
        df = service[
            service["保母姓名"] == caregiver
        ].copy()


        if len(df) == 0:
            continue


        #=========================
        # 取得年月
        #=========================
        df["排班日期"] = pd.to_datetime(
            df["排班日期"]
        )

        year = df["排班日期"].dt.year.iloc[0]
        month = df["排班日期"].dt.month.iloc[0]


        # 月初
        start_date = pd.Timestamp(
            year,
            month,
            1
        )

        # 月底
        last_day = calendar.monthrange(
            year,
            month
        )[1]

        end_date = pd.Timestamp(
            year,
            month,
            last_day
        )


        #=========================
        # 建立完整日期
        #=========================
        dates = pd.date_range(
            start_date,
            end_date,
            freq="D"
        )


        result = pd.DataFrame(
            {
                "日期": dates
            }
        )


        #=========================
        # 計算每日總分鐘
        #=========================
        daily_minutes = (
            df.groupby("排班日期")
            ["排班時間長度(分)"]
            .sum()
        )


        result["排班總時數"] = (
            result["日期"]
            .map(daily_minutes)
            .fillna(0)
        )


        #=========================
        # 建立薪資欄位
        #=========================
        columns = [
            "平日標準",
            "平日加班9-10",
            "平日加班11-12",
            "休假日前２",
            "休假日加班3-8",
            "休假日加班9-12"
        ]


        for col in columns:
            result[col] = 0


        #=========================
        # Sheet名稱
        #=========================
        sheet_name = (
            str(caregiver)[:25]
            + "_result"
        )


        ws = wb.create_sheet(
            title=sheet_name
        )


        #=========================
        # 寫入Excel
        #=========================
        ws.append(
            result.columns.tolist()
        )


        for row in result.itertuples(
            index=False
        ):

            ws.append(
                list(row)
            )


        #=========================
        # 欄寬
        #=========================
        widths = {
            "A":15,
            "B":15,
            "C":15,
            "D":18,
            "E":18,
            "F":18,
            "G":18,
            "H":18
        }


        for col, width in widths.items():
            ws.column_dimensions[col].width = width


    return wb

from salary_rules import apply_salary_rule


# 薪資計算類型
stype = salary_type[caregiver]


# 套用規則
salary_result = apply_salary_rule(
    result,
    stype
)


# 回填結果
for col in salary_result.columns:
    result[col] = salary_result[col]

# 第四階段
# =========================
# 分鐘切割工具
# =========================

def split_weekday(minutes):
    """
    平日計算
    """

    result = {
        "平日標準": 0,
        "平日加班9-10": 0,
        "平日加班11-12": 0
    }


    # 8小時 = 480分鐘
    result["平日標準"] = min(minutes, 480)


    # 8~10小時
    if minutes > 480:
        result["平日加班9-10"] = min(
            minutes - 480,
            120
        )


    # 10~12小時
    if minutes > 600:
        result["平日加班11-12"] = min(
            minutes - 600,
            120
        )


    return result



def split_weekend(minutes):
    """
    假日計算
    """

    result = {
        "休假日前２": 0,
        "休假日加班3-8": 0,
        "休假日加班9-12": 0
    }


    # 前2小時
    result["休假日前２"] = min(
        minutes,
        120
    )


    # 第3~8小時
    if minutes > 120:

        result["休假日加班3-8"] = min(
            minutes - 120,
            360
        )


    # 第9~12小時
    if minutes > 480:

        result["休假日加班9-12"] = min(
            minutes - 480,
            240
        )


    return result



# =========================
# 薪資類型1
# =========================

def calc_type1(row):

    date = row["日期"]
    minutes = row["排班總時數"]


    weekday = date.weekday()
    # 0=星期一
    # 6=星期日


    result = {
        "平日標準":0,
        "平日加班9-10":0,
        "平日加班11-12":0,
        "休假日前２":0,
        "休假日加班3-8":0,
        "休假日加班9-12":0
    }


    # 星期一～五
    if weekday <=4:

        result.update(
            split_weekday(minutes)
        )


    # 星期六日
    else:

        result.update(
            split_weekend(minutes)
        )


    return pd.Series(result)



# =========================
# 薪資類型2
# =========================

def calc_type2(row):

    date = row["日期"]
    minutes = row["排班總時數"]


    result = {
        "平日標準":0,
        "平日加班9-10":0,
        "平日加班11-12":0,
        "休假日前２":0,
        "休假日加班3-8":0,
        "休假日加班9-12":0
    }


    weekday = date.weekday()


    # 星期一～五
    if weekday <=4:

        result.update(
            split_weekday(minutes)
        )


    # 星期六日
    else:

        result.update(
            split_weekday(minutes)
        )


    return pd.Series(result)



# =========================
# 套用薪資規則
# =========================

def apply_salary_rule(df, salary_type):

    if salary_type == 1:

        result = df.apply(
            calc_type1,
            axis=1
        )


    elif salary_type == 2:

        result = df.apply(
            calc_type2,
            axis=1
        )


    else:

        result = pd.DataFrame()


    return result