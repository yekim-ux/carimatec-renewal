import re, sys
# usage: python build_imweb.py genspark/03_DM4K/DM4K.html imweb/03_DM4K_코드위젯.html preview/dm4k.html
src, out_imweb, out_prev = sys.argv[1:4]
s = open(src, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, ('not unique / missing', old[:60], s.count(old))
    s = s.replace(old, new)

# 젠스파크가 이미 넣은 것: 제목 글꼴 고정, 아임웹 헤더 높이 추적(stickyTop), 리플렛 연결(DM4K_LEAFLET_*)
assert 'function stickyTop' in s and 'DM4K_LEAFLET_WIDGET' in s
assert not re.search(r'data-om-|designer2-injected|omelette-injected', s)
assert not re.search(r'<(html|head|body)\b', s)

# 분류 글씨의 PRODUCTS를 전체 제품 페이지로 연결
rep('<span class="dm4k-eyebrow dm4k-hero-fu">PRODUCTS · INDUSTRIAL DLP</span>',
    '<span class="dm4k-eyebrow dm4k-hero-fu"><a href="/3d-printers">PRODUCTS</a> · INDUSTRIAL DLP</span>')

head = ("<!-- DM4K 장비 상세 (/DM4K) — 아임웹 코드 위젯용 본문. 젠스파크 제작(2026-12-04), 사양은 종합브로셔 KR 2026.10 8쪽.\n"
        "     적용 전 할 일: ① img/dm4k-front.png를 아임웹 파일 관리에 올려 주소 교체(JSON-LD image 포함)\n"
        "     ② 아래 DM4K_LEAFLET_URL 또는 DM4K_LEAFLET_WIDGET 채우기 ③ 출력 사례 사진 3장(사용 허락 후) -->\n")
open(out_imweb, 'w', encoding='utf-8', newline='\n').write(head + s)

prev = re.sub(r'src="img/(?!scale/)', 'src="img/dm4k/', s).replace('"image": "img/', '"image": "img/dm4k/')
prev = ('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>DM4K 상세 (검토용)</title><style>html,body{margin:0;background:#000}</style></head><body>\n' + prev + '\n</body></html>\n')
open(out_prev, 'w', encoding='utf-8', newline='\n').write(prev)
print('ok', len(s))
