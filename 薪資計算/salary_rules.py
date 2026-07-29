import pandas as pd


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