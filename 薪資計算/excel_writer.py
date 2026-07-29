from openpyxl.styles import Font, PatternFill, Alignment


def format_sheet(ws):

    # 標題格式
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


    # 自動欄寬

    for col in ws.columns:

        max_length = 0

        col_letter = col[0].column_letter

        for cell in col:

            if cell.value:

                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        ws.column_dimensions[
            col_letter
        ].width = max_length + 3



def save_excel(wb, filename):

    # 所有Sheet格式化

    for ws in wb.worksheets:

        format_sheet(ws)


    wb.save(filename)


    print(
        "完成輸出:",
        filename
    )