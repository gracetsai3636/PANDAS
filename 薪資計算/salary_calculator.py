
import os
import calendar
import pandas as pd


def calc_type1(total_min, weekday):
    """上班類型1"""

    result = {
        "平日標準": 0,
        "平日加班9-10": 0,
        "平日加班11-12": 0,
        "休假日前２": 0,
        "休假日加班3-8": 0,
        "休假日加班9-12": 0,
    }

    if weekday < 5:

        result["平日標準"] = min(total_min, 480)

        if total_min > 480:
            result["平日加班9-10"] = min(total_min - 480, 120)

        if total_min > 600:
            result["平日加班11-12"] = min(total_min - 600, 120)

    else:

        result["休假日前２"] = min(total_min, 120)

        if total_min > 120:
            result["休假日加班3-8"] = min(total_min - 120, 360)

        if total_min > 480:
            result["休假日加班9-12"] = min(total_min - 480, 240)

    return result


def calc_type2(total_min):
    """上班類型2"""

    result = {
        "平日標準": min(total_min, 480),
        "平日加班9-10": 0,
        "平日加班11-12": 0,
        "休假日前２": 0,
        "休假日加班3-8": 0,
        "休假日加班9-12": 0,
    }

    if total_min > 480:
        result["平日加班9-10"] = min(total_min - 480, 120)

    if total_min > 600:
        result["平日加班11-12"] = min(total_min - 600, 120)

    return result


def calculate_time(
    service_file="data/服務紀錄總表.xlsx",
    setting_file="setting/好寶寶系統設定.xlsx",
    output_file="temp/工時計算.xlsx"
):
    """
    工時計算

    Parameters
    ----------
    service_file : str
        服務紀錄總表

    setting_file : str
        好寶寶系統設定.xlsx

    output_file : str
        輸出Excel
    """

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    #==============================
    # 讀取服務資料
    #==============================
    df = pd.read_excel(service_file)

    df = df[
        df["服務狀態"].isin(
            ["已簽退", "服務未遇(新制)"]
        )
    ].copy()

    df["排班日期"] = pd.to_datetime(df["排班日期"])

    #==============================
    # 員工設定
    #==============================
    emp_df = pd.read_excel(
        setting_file,
        sheet_name="員工總表"
    )

    emp_df = emp_df[
        [
            "員工",
            "上班類型"
        ]
    ]

    work_type_dict = dict(
        zip(
            emp_df["員工"],
            emp_df["上班類型"]
        )
    )

    #==============================
    # 開始輸出
    #==============================
    with pd.ExcelWriter(
        output_file,
        engine="openpyxl"
    ) as writer:

        names = sorted(
            df["保母姓名"]
            .dropna()
            .unique()
        )

        for name in names:

            one = df[
                df["保母姓名"] == name
            ].copy()

            raw = one[
                [
                    "保母姓名",
                    "排班日期",
                    "排班時間",
                    "服務時間",
                    "服務時間長度(分)"
                ]
            ].sort_values("排班日期")

            raw.to_excel(
                writer,
                sheet_name=f"{name}_raw",
                index=False
            )

            work_type = work_type_dict.get(
                name,
                1
            )

            first_day = raw["排班日期"].min()

            year = first_day.year
            month = first_day.month

            last_day = calendar.monthrange(
                year,
                month
            )[1]

            dates = pd.date_range(
                start=f"{year}-{month:02d}-01",
                end=f"{year}-{month:02d}-{last_day}"
            )

            total_dict = (
                raw.groupby("排班日期")
                ["服務時間長度(分)"]
                .sum()
                .to_dict()
            )

            rows = []

            for d in dates:

                total = total_dict.get(
                    d,
                    0
                )

                if work_type == 1:
                    data = calc_type1(
                        total,
                        d.weekday()
                    )
                else:
                    data = calc_type2(
                        total
                    )

                rows.append({
                    "日期": d.date(),
                    "排班總時數": total,
                    **data
                })

            result = pd.DataFrame(rows)

            result.to_excel(
                writer,
                sheet_name=f"{name}_result",
                index=False
            )

    print(f"完成：{output_file}")

    return output_file