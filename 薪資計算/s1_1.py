import os
import calendar
import pandas as pd

# ==========================
# 檔案
# ==========================
SERVICE_FILE = r"data/服務紀錄總表.xlsx"
SETTING_FILE = r"setting/好寶寶系統設定.xlsx"
OUTPUT_FILE = r"temp/工時計算.xlsx"

os.makedirs("temp", exist_ok=True)

# ==========================
# 讀取資料
# ==========================
df = pd.read_excel(SERVICE_FILE)

# 保留指定狀態
df = df[df["服務狀態"].isin(["已簽退", "服務未遇(新制)"])].copy()

# 日期格式
df["排班日期"] = pd.to_datetime(df["排班日期"])

# ==========================
# 員工設定
# ==========================
emp_df = pd.read_excel(
    SETTING_FILE,
    sheet_name="員工總表"
)

emp_df = emp_df[["員工", "上班類型"]]

# 員工 -> 上班類型
work_type_dict = dict(zip(emp_df["員工"], emp_df["上班類型"]))

# ==========================
# 計算函式
# ==========================
def calc_type1(total_min, weekday):

    result = {
        "平日標準":0,
        "平日加班9-10":0,
        "平日加班11-12":0,
        "休假日前２":0,
        "休假日加班3-8":0,
        "休假日加班9-12":0,
    }

    if weekday < 5:

        result["平日標準"] = min(total_min,480)

        if total_min>480:
            result["平日加班9-10"] = min(total_min-480,120)

        if total_min>600:
            result["平日加班11-12"] = min(total_min-600,120)

    else:

        result["休假日前２"] = min(total_min,120)

        if total_min>120:
            result["休假日加班3-8"] = min(total_min-120,360)

        if total_min>480:
            result["休假日加班9-12"] = min(total_min-480,240)

    return result


def calc_type2(total_min):

    result = {
        "平日標準":min(total_min,480),
        "平日加班9-10":0,
        "平日加班11-12":0,
        "休假日前２":0,
        "休假日加班3-8":0,
        "休假日加班9-12":0,
    }

    if total_min>480:
        result["平日加班9-10"] = min(total_min-480,120)

    if total_min>600:
        result["平日加班11-12"] = min(total_min-600,120)

    return result


# ==========================
# 開始輸出
# ==========================
with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    names = sorted(df["保母姓名"].dropna().unique())

    for name in names:

        one = df[df["保母姓名"] == name].copy()

        #--------------------
        # raw
        #--------------------
        raw = one[
            [
                "保母姓名",
                "排班日期",
                "排班時間",
                "服務時間",
                "服務時間長度(分)"
            ]
        ].sort_values("排班日期")

        sheet_raw = f"{name}_raw"
        raw.to_excel(writer,
                     sheet_name=sheet_raw,
                     index=False)

        #--------------------
        # 上班類型
        #--------------------
        work_type = work_type_dict.get(name,1)

        #--------------------
        # 日期範圍
        #--------------------
        first_day = raw["排班日期"].min()

        year = first_day.year
        month = first_day.month

        last_day = calendar.monthrange(year,month)[1]

        dates = pd.date_range(
            start=f"{year}-{month:02d}-01",
            end=f"{year}-{month:02d}-{last_day}"
        )

        #--------------------
        # 每日分鐘
        #--------------------
        total_dict = (
            raw.groupby("排班日期")["服務時間長度(分)"]
            .sum()
            .to_dict()
        )

        rows = []

        for d in dates:

            total = total_dict.get(d,0)

            if work_type == 1:
                data = calc_type1(total,d.weekday())
            else:
                data = calc_type2(total)

            rows.append({
                "日期":d.date(),
                "排班總時數":total,
                **data
            })

        result = pd.DataFrame(rows)

        sheet_result = f"{name}_result"

        result.to_excel(
            writer,
            sheet_name=sheet_result,
            index=False
        )

print("完成：",OUTPUT_FILE)