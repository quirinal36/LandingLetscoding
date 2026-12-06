# 상단 간판(4,450×1,500mm) RGB PDF를 가로 A4 2장으로 나눠 출력한다. 두 장은 5mm 겹친다.
#   python3 output/ai-edu-expo/export-signboard-a4.py
# 이어 붙인 전체 크기는 가로 568mm(원본의 약 1/7.8). 일반 프린터의 인쇄 불가 여백(약 5mm) 밖에 그림을 둔다.
# ① 오른쪽 흰 여백을 그림 끝선에서 잘라 ②의 왼쪽 겹침 표시(5mm)에 맞춰 덮어 붙인다.
import pathlib, fitz

root = pathlib.Path(__file__).resolve().parents[2]
src_path = root / 'output/pdf/expo-signboard-4450x1500/signboard-4450x1500-rgb.pdf'
out_path = root / 'output/pdf/expo-signboard-4450x1500/signboard-4450x1500-a4-2pages.pdf'

mm = 72 / 25.4
PAGE_W, PAGE_H = 297 * mm, 210 * mm
TOTAL_W = 568 * mm          # 이어 붙였을 때 간판 전체 폭
OVERLAP = 5 * mm            # 두 장이 겹치는 폭(출력 크기 기준)

src = fitz.open(src_path)
sw, sh = src[0].rect.width, src[0].rect.height
scale = TOTAL_W / sw
total_h = sh * scale
piece_w = TOTAL_W / 2 + OVERLAP / 2
x0 = (PAGE_W - piece_w) / 2
y0 = (PAGE_H - total_h) / 2
assert x0 >= 4.9 * mm and y0 >= 4.9 * mm, (x0 / mm, y0 / mm)

out = fitz.open()
gray = (0.45, 0.45, 0.45)
FONT = '/System/Library/Fonts/AppleSDGothicNeo.ttc'  # macOS 기본 한글 글꼴(안내 문구용)
for n in (1, 2):
    # 출력 좌표에서 이 장이 담는 간판 구간
    left = 0 if n == 1 else TOTAL_W / 2 - OVERLAP / 2
    clip = fitz.Rect(left / scale, 0, (left + piece_w) / scale, sh)
    page = out.new_page(width=PAGE_W, height=PAGE_H)
    art = fitz.Rect(x0, y0, x0 + piece_w, y0 + total_h)
    page.show_pdf_page(art, src, 0, clip=clip)
    page.insert_font(fontname='sd', fontfile=FONT)

    # 겹침 구간 경계(위·아래 여백의 눈금)와 표시
    if n == 1:
        a, b = art.x1 - OVERLAP, art.x1
        note = '① 오른쪽 여백을 그림 끝선에서 자르고, ②의 겹침 표시에 맞춰 위에 붙이세요.'
    else:
        a, b = art.x0, art.x0 + OVERLAP
        note = '② 왼쪽 눈금 사이 5mm가 ①과 겹치는 부분입니다. 이 위에 ①을 덮어 붙이세요.'
    for x in (a, b):
        for ya, yb in ((art.y0 - 1.5 * mm, art.y0 - 5 * mm), (art.y1 + 1.5 * mm, art.y1 + 5 * mm)):
            page.draw_line((x, ya), (x, yb), color=gray, width=0.4)
    page.insert_text((min(a, b) - (16 * mm if n == 1 else -7 * mm), art.y0 - 2.2 * mm), '겹침 5mm', fontname='sd', fontsize=6.5, color=gray)
    page.insert_text((x0 + 8 * mm, PAGE_H - 3 * mm), f'{n}/2  ' + note, fontname='sd', fontsize=7, color=gray)

out.set_metadata({'title': f'렛츠코딩 라운지 & 스튜디오 · 상단 간판 A4 2장 분할', 'creator': src.metadata.get('creator', '')})
out.save(out_path, garbage=3, deflate=True)
print('OK', out_path.relative_to(root), f'전체 {TOTAL_W / mm:.0f}×{total_h / mm:.1f}mm, 장당 그림 {piece_w / mm:.1f}mm, 여백 좌우 {x0 / mm:.1f}·위아래 {y0 / mm:.1f}mm')
