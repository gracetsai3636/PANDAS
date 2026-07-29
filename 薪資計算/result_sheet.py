import pandas as pd
import calendar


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
            ["服務時間長度(分)"]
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