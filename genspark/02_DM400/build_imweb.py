import sys
src, out_imweb, out_prev = sys.argv[1:4]
s = open(src, encoding='utf-8').read().replace('\r\n', '\n')
def rep(old, new):
    global s
    assert s.count(old) == 1, ('count', s.count(old), old[:60])
    s = s.replace(old, new)

# 1. 히어로 분류 글씨: PRODUCTS → 전체 제품 페이지 링크
rep('<p class="dm4-hero-kicker dm4-hero-fu">PRODUCTS · INDUSTRIAL DLP</p>',
    '<p class="dm4-hero-kicker dm4-hero-fu"><a href="/3d-printers" style="color:inherit;text-decoration:none">PRODUCTS</a> · INDUSTRIAL DLP</p>')
# 2. 첫 줄 주석 교체
rep('<!-- DM400 상세 페이지 · 아임웹 /DM400 · 본문 전용(헤더·푸터 제외) -->\n', '')
# 실제 크기 비교(종합브로셔 라인 그림, 사람 170cm) — 사양 섹션 아래
NL = chr(10)
rep('  <!-- 9. WORKS WITH -->',
    '  <!-- 8-1. 실제 크기 비교 -->' + NL +
    '  <section class="dm4-sec" data-dm4-sec><div class="dm4-wrap"><figure class="dm4-sizecmp">'
    '<img src="img/scale/scale-dm400-white.png" alt="사람(170cm)과 DM400 크기 비교" loading="lazy" width="415" height="424">'
    '<figcaption>실제 크기 비교 · 사람 키 170cm 기준</figcaption></figure></div></section>' + NL + NL +
    '  <!-- 9. WORKS WITH -->')
rep('</style>' + NL + NL + '<div id="dm400">',
    '#dm400 .dm4-sizecmp{margin:0 auto;max-width:480px;text-align:center}#dm400 .dm4-sizecmp img{width:100%;height:auto;margin:0 auto}#dm400 .dm4-sizecmp figcaption{margin-top:14px;font-size:14px;color:var(--dm4-gray)}' + NL + '</style>' + NL + NL + '<div id="dm400">')
# 포인트 색: 장비 유리색(붉은 덮개 유리) — 주황 #E8401C → #E8141F, hover #C2050E (2026-12 사용자 결정)
s = s.replace('--dm4-accent:#E8141F','--dm4-accent:#E8141F;--dm4-accent-hover:#C2050E;--dm4-tint:#2A0A0C')
import re as _re
s = _re.sub(r'#E8401C', '#E8141F', s, flags=_re.I)
s = s.replace('rgba(232,64,28', 'rgba(232,20,31')
for bad in ('data-om-id', 'data-om-text-id', 'data-src-ver', 'designer2-injected', 'omelette-injected'):
    assert bad not in s, bad

head = ("<!-- DM400 장비 상세 (/DM400) — 아임웹 코드 위젯용 본문. 젠스파크 제작(2026-12-04), 사양은 종합브로셔 KR 2026.10 7쪽(DLP vs SLA는 3쪽).\n"
        "     적용 전 할 일: ① img/… 사진 3장(dm400-front.png, dm400-closed.png, dm400-automation.png)을 아임웹 파일 관리에 올려 주소 교체(JSON-LD image 포함)\n"
        "     ② 아래 DM4_LEAFLET_WIDGET에 기존 리플렛 다운로드 위젯 id 입력 -->\n")
open(out_imweb, 'w', encoding='utf-8', newline='\n').write(head + s)

prev = s.replace('src="img/', 'src="img/dm400/').replace('img/dm400/scale/', 'img/scale/').replace('"image": "img/', '"image": "img/dm400/')
prev = ('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>DM400 상세 (검토용)</title><style>html,body{margin:0;background:#000}</style></head><body>\n' + prev + '\n</body></html>\n')
open(out_prev, 'w', encoding='utf-8', newline='\n').write(prev)
print('ok', len(s))
