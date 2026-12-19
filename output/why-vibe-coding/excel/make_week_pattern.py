"""PC 사용 기록으로 1주일 사용 패턴 엑셀을 만든다. 사용법: python3 make_week_pattern.py 가상_PC_사용기록.xlsx 결과.xlsx
원본은 ExcelAutomation 저장소의 00_원본데이터/가상_PC_사용기록.xlsx (실습용 가상 자료). openpyxl과 xlsxwriter가 필요하다."""
import sys
from datetime import datetime, timedelta
from openpyxl import load_workbook
import xlsxwriter

START, HOURS = datetime(2026, 3, 9), range(8, 19)
PROGRAMS = [("엑셀", "Microsoft Excel"), ("아웃룩 메일", "Microsoft Outlook"), ("영업관리 ERP", "영업관리 ERP"),
            ("팀즈", "Microsoft Teams"), ("크롬", "Google Chrome")]
src = list(load_workbook(sys.argv[1], data_only=True).active.iter_rows(min_row=2, values_only=True))
mins = lambda t: t.hour * 60 + t.minute
week = [r for r in src if START <= r[0] < START + timedelta(5)]

wb = xlsxwriter.Workbook(sys.argv[2])
F = lambda **k: wb.add_format({"font_name": "맑은 고딕", "font_size": 16, "font_color": "#172033", "valign": "vcenter", **k})
ws, data = wb.add_worksheet("사용 패턴"), wb.add_worksheet("사용 기록")

# 사용 기록 시트: 한 달 치 원본
for c, (t, w) in enumerate([("날짜", 13), ("요일", 7), ("시작시각", 11), ("종료시각", 11), ("사용시간(분)", 14), ("프로그램", 24), ("파일명", 42)]):
    data.write(0, c, t, F(font_size=11, bold=True, font_color="#FFFFFF", bg_color="#172033")); data.set_column(c, c, w)
plain, date, clock = F(font_size=11), F(font_size=11, num_format="yyyy-mm-dd"), F(font_size=11, num_format="hh:mm")
for i, r in enumerate(src, 1):
    data.write_datetime(i, 0, r[0], date); data.write(i, 1, r[1], plain)
    data.write_datetime(i, 2, r[2], clock); data.write_datetime(i, 3, r[3], clock)
    data.write(i, 4, r[4], plain); data.write(i, 5, r[5], plain); data.write(i, 6, r[6], plain)
data.freeze_panes(1, 0); data.autofilter(0, 0, len(src), 6)
D, B, E, M, P = (f"'사용 기록'!${c}$2:${c}${len(src)+1}" for c in "ACDEF")

# 사용 패턴 시트: B~M열은 요일·시간대, O~R열은 프로그램별. 계산값도 함께 넣어 보호된 보기에서도 숫자가 보인다.
ws.hide_gridlines(2)
for a, b, px in ((0, 0, 20), (1, 1, 126), (2, 12, 66), (13, 13, 40), (14, 14, 170), (15, 15, 110), (16, 16, 84), (17, 17, 210), (18, 18, 20)): ws.set_column_pixels(a, b, px)
for r, px in enumerate((12, 56, 10, 44, 38, 58, 58, 58, 58, 58, 58, 16, 34)): ws.set_row_pixels(r, px)
IN = "$D$13"
total = sum(r[4] for r in week)
ALL = f'SUMIFS({M},{D},">="&{IN},{D},"<="&{IN}+4)/60'  # 19시 이후 기록도 합계에는 들어간다
ws.merge_range(1, 1, 1, 17, "", F(font_size=24, bold=True))
ws.write_formula(1, 1, f'="1주일 컴퓨터 사용 패턴   "&TEXT({IN},"m월 d일")&"부터 "&TEXT({IN}+4,"m월 d일")&"까지 "&TEXT({ALL},"0.0")&"시간"',
                 F(font_size=24, bold=True), f"1주일 컴퓨터 사용 패턴   3월 9일부터 3월 13일까지 {total/60:.1f}시간")
ws.write(3, 1, "언제 썼나요 (분)", F(font_size=18, bold=True)); ws.write(3, 14, "무엇을 썼나요", F(font_size=18, bold=True))
head = dict(font_color="#5A657B", font_size=14)
for k, h in enumerate(HOURS): ws.write(4, 2 + k, h, F(num_format='0"시"', align="center", **head))
for c, t, a in ((14, "프로그램", "left"), (15, "시간", "right"), (16, "비율", "right"), (17, "", "left")): ws.write(4, c, t, F(align=a, **head))
cell = F(align="center", num_format="0", border=2, border_color="#FFFFFF")
sums = [0] * len(HOURS)
for d in range(5):
    day, row = START + timedelta(d), 5 + d
    ws.write_formula(row, 1, f"={IN}+{d}", F(bold=True, num_format="[$-412]m/d (aaa)", align="left"), (day - datetime(1899, 12, 30)).days)
    for k, h in enumerate(HOURS):
        v = sum(max(0, min(mins(r[3]), h*60+60) - max(mins(r[2]), h*60)) for r in week if r[0] == day); sums[k] += v
        H = f"{chr(67+k)}$5"; lo, hi = f"({H}/24)", f"(({H}+1)/24)"
        # 한 기록이 여러 시간대에 걸치면 겹친 분만 나눠 센다
        ws.write_formula(row, 2 + k, f"=ROUND(1440*SUMPRODUCT(({D}=$B{row+1})*({B}<{hi})*({E}>{lo})*(({E}<{hi})*{E}+({E}>={hi})*{hi}-({B}>{lo})*{B}-({B}<={lo})*{lo})),0)", cell, v)
foot = dict(bold=True)
ws.write(10, 1, "합계", F(**foot))
for k in range(len(HOURS)): c = chr(67+k); ws.write_formula(10, 2 + k, f"=SUM({c}6:{c}10)", F(align="center", num_format="0", **foot), sums[k])
ws.conditional_format(5, 2, 9, 12, {"type": "cell", "criteria": ">=", "value": 30, "format": wb.add_format({"font_color": "#FFFFFF", "bold": True})})
ws.conditional_format(5, 2, 9, 12, {"type": "2_color_scale", "min_type": "num", "max_type": "num", "min_value": 0, "max_value": 60, "min_color": "#F0F3FB", "max_color": "#1B3FBD"})

left = total
for k, (name, raw) in enumerate(PROGRAMS + [("그 외", None)]):
    row = 5 + k
    v = sum(r[4] for r in week if r[5] == raw) if raw else left; left -= v
    f = f'=SUMIFS({M},{D},">="&{IN},{D},"<="&{IN}+4,{P},"{raw}")/60' if raw else f"={ALL}-SUM(P6:P10)"
    ws.write(row, 14, name, F())
    ws.write_formula(row, 15, f, F(bold=True, align="right", num_format='0.0"시간"'), v / 60)
    ws.write_formula(row, 16, f"=P{row+1}/SUM($P$6:$P$11)", F(align="right", num_format="0%", font_color="#5A657B"), v / total)
    ws.write_formula(row, 17, f"=P{row+1}", F(indent=1), v / 60)
ws.conditional_format(5, 17, 10, 17, {"type": "data_bar", "data_bar_2010": True, "bar_only": True, "bar_solid": True, "bar_color": "#2F6FE0", "min_type": "num", "min_value": 0, "max_type": "max"})

note = F(font_size=11, font_color="#5A657B")
ws.write(12, 1, "시작 날짜(월요일)", note); ws.merge_range(12, 3, 12, 4, "", F(font_size=11, font_color="#0000FF", num_format="yyyy-mm-dd", border=1, border_color="#C9D1E0"))
ws.write_datetime(12, 3, START, F(font_size=11, font_color="#0000FF", num_format="yyyy-mm-dd", border=1, border_color="#C9D1E0"))
ws.write(12, 5, "3월의 다른 월요일로 바꾸면 표가 다시 계산됩니다. 실습용 가상 기록입니다.", note)
ws.set_landscape(); ws.fit_to_pages(1, 1); ws.print_area(0, 0, 11, 18)
wb.close(); print("기록", len(week), "행,", total, "분")
