
import pandas as pd


def create_raw_sheet(wb, service, caregivers):
    """
    建立每位保母 raw 工作表

    欄位:
    保母姓名
    排班日期
    排班時間
    服務時間長度(分)
    """

    for caregiver in caregivers:

        #=========================
        # 篩選該保母資料
        #=========================
        df = service[
            service["保母姓名"] == caregiver
        ].copy()


        #=========================
        # 只保留需要欄位
        #=========================
        df = df[
            [
                "保母姓名",
                "排班日期",
                "排班時間",
                "服務時間長度(分)"
            ]
        ]


        #=========================
        # 排序
        #=========================
        df = df.sort_values(
            [
                "保母姓名",
                "排班日期",
                "排班時間"
            ]
        )


        #=========================
        # 建立Sheet名稱
        # Excel限制31字
        #=========================
        sheet_name = str(caregiver)[:25] + "_raw"

        ws = wb.create_sheet(
            title=sheet_name
        )


        #=========================
        # 寫入標題
        #=========================
        ws.append(
            df.columns.tolist()
        )


        #=========================
        # 寫入資料
        #=========================
        for row in df.itertuples(index=False):

            ws.append(
                list(row)
            )


        #=========================
        # 欄寬調整
        #=========================
        widths = {
            "A":15,
            "B":15,
            "C":15,
            "D":20
        }


        for col, width in widths.items():

            ws.column_dimensions[col].width = width


    return wb