from openpyxl import load_workbook
import os

def excel_to_txt(excel_path):
    # 加载工作簿并选择第一个工作表
    wb = load_workbook(excel_path, read_only=True)
    ws = wb.active

    # 初始化参数
    start_row = 5
    column = 3 # C列
    column1 = 10 # J列
    courses = []

    # 循环读取数据直到空单元格
    row = start_row
    while True:
        cell = ws.cell(row=row, column=column)
        cell1 = ws.cell(row=row, column=column1)
        if cell.value is None or str(cell.value).strip() == '':
            break
        courses.append(f"课程：{cell.value},上课时间地点：{cell1.value}")
        row += 1

    # 合并结果字符串
    result_str = '\n'.join(courses)

    # 关闭工作簿
    wb.close()

    # 确定TXT文件路径
    # txt_path = os.path.splitext(excel_path)[0] + '.txt'
    txt_path = os.path.dirname(excel_path) + '/course' + '.txt'

    # 将结果字符串写入TXT文件
    with open(txt_path, 'w', encoding='utf-8') as txt_file:
        txt_file.write(result_str)

    # 返回TXT文件路径
    return txt_path