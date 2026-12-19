"""폴더 크기 목록으로 엑셀 용량 지도를 그린다. 사용법: python3 make_disk_map.py 결과.xlsx
크기(GB)는 TreeSize 화면에서 읽히는 값이고, '나머지'는 상위 폴더 크기에서 읽힌 값을 뺀 것이다."""
import sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.formatting.rule import DataBarRule
from openpyxl.utils import get_column_letter as L

FREE = 63.1
TREE = [
    ("Users", 134.3, "2F6FE0", [
        ("AppData", 114.4, [
            ("Local", 95.0, [("Docker", 12.5), ("uv 캐시", 12.2), ("Microsoft", 7.1), ("나머지 (npm-cache, Adobe, Google 등)", 63.2)]),
            ("Roaming 등", 19.4)]),
        (".vscode", 6.4), (".codex", 3.1), ("나머지", 10.4)]),
    ("Program Files", 40.0, "7A55D6", []),
    ("Windows", 38.3, "0F8F8C", [("WinSxS", 17.2), ("System32", 7.9), ("나머지", 13.2)]),
    ("ProgramData", 29.9, "D9772B", [("Virtual Hard Disks", 22.3), ("나머지", 7.6)]),
    ("그 외 폴더", 19.4, "5B6B86", []),
    ("C 바로 아래 파일 6개", 12.9, "B04A7A", []),
    ("휴지통", 8.0, "8A8F2A", []),
]
FONT, TOP, W, H = "맑은 고딕", 7, 112, 60  # 지도는 7행부터 112열 x 60행의 작은 칸에 그린다
wb = Workbook(); ws = wb.active; ws.title = "용량 지도"; data = wb.create_sheet("데이터")
fill = lambda c: PatternFill("solid", fgColor=c)
mix = lambda c, t: "".join(f"{round(int(c[i:i+2],16)*(1-t)+255*t):02X}" for i in (0, 2, 4))
line = Side(style="medium", color="FFFFFF")

def squarify(items, x, y, w, h):
    """넓이가 크기에 비례하고 되도록 정사각형에 가까운 네모로 나눈다."""
    items = sorted(items, key=lambda n: -n[1]); total = sum(n[1] for n in items); scale = w * h / total; out = []
    while items:
        side, row, best = min(w, h), [], None
        for n in items:
            a = [m[1] * scale for m in row + [n]]; s = sum(a); worst = max(max(side*side*v/s/s, s*s/side/side/v) for v in a)
            if best is not None and worst > best: break
            row.append(n); best = worst
        thick = sum(m[1] for m in row) * scale / side; pos = 0
        for m in row:
            ln = m[1] * scale / thick
            out.append((m, (x, y+pos, thick, ln) if w >= h else (x+pos, y, ln, thick))); pos += ln
        if w >= h: x += thick; w -= thick
        else: y += thick; h -= thick
        items = items[len(row):]
    return out

def box(x0, y0, x1, y1, color, text, white, size, bold=True, top=False):
    """칸을 병합해 색을 칠하고 이름을 적는다. 좌표는 지도 안의 칸 번호, 끝은 포함하지 않는다."""
    r0, r1, c0, c1 = TOP+y0, TOP+y1-1, 2+x0, 2+x1-1
    for r in range(r0, r1+1):
        for c in range(c0, c1+1):
            q = ws.cell(r, c); q.fill = fill(color)
            q.border = Border(left=line if c == c0 else None, right=line if c == c1 else None, top=line if r == r0 else None, bottom=line if r == r1 and not top else None)
    ws.merge_cells(start_row=r0, end_row=r1, start_column=c0, end_column=c1)
    q = ws.cell(r0, c0, text); q.font = Font(name=FONT, size=size, bold=bold, color="FFFFFF" if white else "172033")
    q.alignment = Alignment(horizontal="left", vertical="center" if top else "top", wrap_text=not top, indent=0 if x1-x0 < 12 else 1)

def draw(name, gb, kids, rect, color, depth):
    x0, y0, x1, y1 = (round(v) for v in (rect[0], rect[1], rect[0]+rect[2], rect[1]+rect[3]))
    tone = mix(color, min(.78, depth * .2)); white = depth < 2; big = (x1-x0)*(y1-y0)
    if not kids: return box(x0, y0, x1, y1, tone, f"{name}\n{gb:.1f} GB", white, 10 if big <= 150 or x1-x0 < 9 else 16 if big > 500 else 12)
    box(x0, y0, x1, y0+3, tone, f"{name}  {gb:.1f} GB", white, 16 if depth == 0 else 12, top=True)
    for r in range(TOP+y0+3, TOP+y1):
        for c in range(2+x0, 2+x1): ws.cell(r, c).fill = fill(tone)
    for (n, r) in squarify(kids, x0+1, y0+3, x1-x0-2, y1-y0-4):
        draw(n[0], n[1], n[2] if len(n) > 2 else [], r, color, depth+1)

# 데이터 시트
rows = []
def walk(n, path, kids):
    for k in kids:
        sub = k[2] if len(k) > 2 else []; p = path + " > " + k[0]; rows.append((p, k[0], k[1], "아니요" if sub else "예")); walk(k[0], p, sub)
for n, gb, color, kids in TREE: rows.append((n, n, gb, "아니요" if kids else "예")); walk(n, n, kids)
used = sum(t[1] for t in TREE)
for c, (t, w) in enumerate([("경로", 58), ("이름", 38), ("크기 (GB)", 12), ("사용량 중 비율", 16), ("가장 안쪽 항목", 16)], 1):
    q = data.cell(1, c, t); q.font = Font(name=FONT, bold=True, color="FFFFFF"); q.fill = fill("172033"); data.column_dimensions[L(c)].width = w
for i, r in enumerate(rows, 2):
    for c, v in enumerate((r[0], r[1], r[2], f"=C{i}/$C${len(rows)+2}", r[3]), 1):
        q = data.cell(i, c, v); q.font = Font(name=FONT, color="0000FF" if c == 3 else "000000")
    data.cell(i, 3).number_format = "0.0"; data.cell(i, 4).number_format = "0.0%"
e = len(rows) + 2
for c, v in enumerate(("사용 중 합계 (가장 안쪽 항목)", None, f'=SUMIFS(C2:C{e-1},E2:E{e-1},"예")'), 1): data.cell(e, c, v).font = Font(name=FONT, bold=True)
data.cell(e+1, 1, "남은 공간").font = Font(name=FONT); data.cell(e+1, 3, FREE).font = Font(name=FONT, color="0000FF")
data.cell(e, 3).number_format = data.cell(e+1, 3).number_format = "0.0"
data.cell(e+3, 1, "출처: TreeSize 화면(C 드라이브)에서 읽은 값. '나머지'와 '그 외 폴더', 'Roaming 등'은 상위 크기에서 읽은 값을 뺀 계산값입니다.").font = Font(name=FONT, color="666666")
data.cell(e+4, 1, "지도의 네모는 파일을 만들 때 그려집니다. 이 시트의 숫자를 고쳐도 네모 크기는 바뀌지 않으며, make_disk_map.py를 다시 실행해야 합니다.").font = Font(name=FONT, color="666666")
data.freeze_panes = "A2"

# 지도 시트
for c in range(1, W+4): ws.column_dimensions[L(c)].width = 1.0 + 5/7
P = W + 4
for c, w in ((P, 30), (P+1, 34), (P+2, 2)): ws.column_dimensions[L(c)].width = w
for r in range(1, TOP+H+2): ws.row_dimensions[r].height = 9
ws.merge_cells(start_row=2, end_row=5, start_column=2, end_column=W+1)
q = ws.cell(2, 2, f"C 드라이브 용량 지도   사용 중 {used:.1f} GB, 남은 공간 {FREE} GB"); q.font = Font(name=FONT, size=22, bold=True, color="172033"); q.alignment = Alignment(vertical="center")
used_h = round(H * used / (used + FREE))
for (n, r) in squarify([(t[0], t[1], t) for t in TREE], 0, 0, W, used_h): draw(n[0], n[1], n[2][3], r, n[2][2], 0)
box(0, used_h, W, H, "DCE3EE", f"남은 공간\n{FREE} GB", False, 16)
ws.merge_cells(start_row=2, end_row=5, start_column=P, end_column=P+1)
q = ws.cell(2, P, "큰 항목 10개"); q.font = Font(name=FONT, size=18, bold=True, color="172033"); q.alignment = Alignment(vertical="center")
top = sorted((i for i, r in enumerate(rows, 2) if r[3] == "예" and not r[1].startswith(("나머지", "그 외", "Roaming"))), key=lambda i: -rows[i-2][2])[:10]
for k, i in enumerate(top):
    r = TOP + k*6
    for c, v, h in ((P, f"='데이터'!B{i}", "left"), (P+1, f"='데이터'!C{i}", "right")):
        ws.merge_cells(start_row=r, end_row=r+5, start_column=c, end_column=c); q = ws.cell(r, c, v); q.font = Font(name=FONT, size=14, bold=c > P, color="172033"); q.alignment = Alignment(horizontal=h, vertical="center")
        for rr in range(r, r+6): ws.cell(rr, c).border = Border(bottom=Side(style="thin", color="D5DBE6") if rr == r+5 else None)
    ws.cell(r, P+1).number_format = '0.0" GB"'
ws.conditional_formatting.add(f"{L(P+1)}{TOP}:{L(P+1)}{TOP+59}", DataBarRule("num", 0, "max", None, color="8FB2F5"))
ws.sheet_view.showGridLines = False; ws.sheet_view.zoomScale = 70
ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True
wb.calculation.fullCalcOnLoad = True
wb.save(sys.argv[1]); print("사용 중", round(used, 1), "행", len(rows))
