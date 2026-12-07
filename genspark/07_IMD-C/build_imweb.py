"""IMD-C 젠스파크 완성본 → 아임웹 코드 위젯 본문 + 검토용 미리보기.
사용: python build_imweb.py genspark/07_IMD-C/IMD-C.html imweb/07_IMD-C_코드위젯.html preview/imd-c.html
"""
import re, sys
src, out_imweb, out_prev = sys.argv[1:4]
s = open(src, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n >= 1, ('missing', old[:60])
    s = s.replace(old, new) if count == 0 else s.replace(old, new, count)

# 0. point colour = IMD-C glass colour (2026-12-04 사용자 승인: 포인트 #93255A, hover #721843, tint #F9EBF2)
#    젠스파크 원본의 주황(#E8401C / #CF3615 / rgba(232,64,28,a))을 그대로 바꿈
rep("--imdc-accent:#E8401C;--imdc-accent-dk:#CF3615;", "--imdc-accent:#93255A;--imdc-accent-dk:#721843;--imdc-tint:#F9EBF2;")
s = s.replace('#E8401C', '#93255A').replace('#e8401c', '#93255A').replace('#CF3615', '#721843')
s = s.replace('rgba(232,64,28,', 'rgba(147,37,90,')
assert not re.search(r'(?i)#e8401c|#cf3615|232,\s*64,\s*28', s)

# 1. Imweb theme heading font guard + category label css
rep("#imd-c ul{list-style:none}",
    "#imd-c ul{list-style:none}\n/* Imweb: keep headings off the site theme font */\n#imd-c h1,#imd-c h2,#imd-c h3,#imd-c h4{font-family:var(--imdc-kr)}\n#imd-c .imdc-hero-title{font-family:var(--imdc-en)}")
rep("</style>",
    "/* product category (산업용 · 데스크탑 · 바이오) */\n#imd-c .imdc-hero-cat{display:block;font-family:var(--imdc-en);font-size:14px;font-weight:600;letter-spacing:.12em;color:var(--imdc-accent);text-transform:uppercase;margin-bottom:14px}\n#imd-c .imdc-hero-cat a{color:inherit}\n#imd-c .imdc-hero-cat a:hover{text-decoration:underline}\n@media (max-width:768px){#imd-c .imdc-hero-cat{order:0;padding:0 20px;font-size:12px;margin-bottom:8px}}\n</style>")
# 2. sticky bar offset follows Imweb header
rep("transform:translateY(calc(-100% - var(--imdc-sticky-top)))",
    "transform:translateY(calc(-100% - var(--imdc-bar-off, var(--imdc-sticky-top))))")
rep("  function stickyTop(){ return parseFloat(getComputedStyle(root).getPropertyValue('--imdc-sticky-top')) || 0; }",
"""  var imdcHdrSel = '._fixed_header_section, #doz_header_wrap, #doz_header, [class*="fixed_header"], [class*="mobile_header"]', imdcLastTop = -1;
  function stickyTop(){
    /* follow the Imweb fixed header: lowest bottom edge of a fixed/sticky header element */
    var h = 0;
    document.querySelectorAll(imdcHdrSel).forEach(function(el){
      if(root.contains(el)) return;
      var cs = getComputedStyle(el); if(cs.position !== 'fixed' && cs.position !== 'sticky') return;
      if(cs.display === 'none' || cs.visibility === 'hidden') return;
      var b = el.getBoundingClientRect(); if(b.height > 0 && b.top <= 1 && b.bottom > h && b.bottom < 260) h = b.bottom;
    });
    h = Math.round(h) || (parseFloat(getComputedStyle(root).getPropertyValue('--imdc-sticky-top')) || 0);
    if(h !== imdcLastTop){ imdcLastTop = h; bar.style.top = h + 'px'; bar.style.setProperty('--imdc-bar-off', h + 'px'); }
    return h;
  }""")
# 3. category breadcrumb in hero
rep('<h1 class="imdc-hero-title imdc-hero-fu">IMD-C</h1>',
    '<p class="imdc-hero-cat imdc-hero-fu"><a href="/3d-printers">PRODUCTS</a> · DESKTOP</p>\n      <h1 class="imdc-hero-title imdc-hero-fu">IMD-C</h1>')
# 3-1. real-size comparison (종합브로셔 라인 그림, 사람 170cm · 책상 h72cm)
rep("</style>",
    "/* real-size comparison */\n#imd-c .imdc-scale{margin:72px auto 0;max-width:520px;text-align:center}\n#imd-c .imdc-scale .imdc-label{font-size:17px;margin-bottom:10px}\n#imd-c .imdc-scale-h{font-size:28px;font-weight:700;color:var(--imdc-ink);letter-spacing:-.02em}\n#imd-c .imdc-scale img{display:block;width:100%;height:auto;margin:28px auto 0}\n#imd-c .imdc-scale figcaption{font-size:15px;color:var(--imdc-sub);margin-top:14px}\n@media (max-width:768px){#imd-c .imdc-scale{margin-top:40px;max-width:none}#imd-c .imdc-scale-h{font-size:21px}#imd-c .imdc-scale img{margin-top:18px}#imd-c .imdc-scale figcaption{font-size:13px}}\n</style>")
rep('      <div class="imdc-acc imdc-rv">',
    '      <figure class="imdc-scale imdc-rv">\n'
    '        <span class="imdc-label">REAL SIZE</span>\n'
    '        <h3 class="imdc-scale-h">실제 크기 비교</h3>\n'
    '        <img src="img/scale/scale-iml-imdc-dark.png" alt="사람(170cm)과 IMD-C 크기 비교" width="709" height="463" loading="lazy">\n'
    '        <figcaption>사람 키 170cm, 책상 높이 72cm 기준</figcaption>\n'
    '      </figure>\n'
    '      <div class="imdc-acc imdc-rv">')

# 4. leaflet links -> #leaflet
s = re.sub(r'href="IMD-C_Leaflet\.pdf" download="IMD-C_Leaflet\.pdf"', 'href="#leaflet"', s)
assert 'IMD-C_Leaflet.pdf' not in s
# 5. JSON-LD image: real Imweb URL after upload
rep('"image": "https://carimatec.co.kr/img/imd-c-front.png",', '"image": "img/imd-c-front.png",')
leaflet_js = """
<script>
(function(){
  /* "#leaflet" 링크를 아임웹 파일 다운로드 버튼의 링크로 바꿈.
     적용할 때: /IMD-C 페이지의 기존 리플렛 버튼 위젯 id를 아래 IMDC_LEAFLET에 넣고, 그 위젯은 CSS로 숨김. */
  var IMDC_LEAFLET = '#IMDC_LEAFLET_WIDGET_ID';
  function imdcLeaflet(){
    var src = document.querySelector(IMDC_LEAFLET + ' a[href]');
    var href = src && src.getAttribute('href');
    if(!href || href === '#' || href.indexOf('javascript') === 0) return false;
    document.querySelectorAll('#imd-c a[href="#leaflet"]').forEach(function(a){ a.setAttribute('href', href); });
    return true;
  }
  if(!imdcLeaflet()){ var n = 0, t = setInterval(function(){ if(imdcLeaflet() || ++n > 20) clearInterval(t); }, 300); }
})();
</script>
"""
rep('<script type="application/ld+json">', leaflet_js.strip() + '\n\n<script type="application/ld+json">')
head = "<!-- IMD-C 장비 상세 (/IMD-C) — 아임웹 코드 위젯용 본문. 젠스파크 제작(2026-12-04), 사양은 종합브로셔 KR 2026.10 9쪽.\n     적용 전 할 일: ① img/imd-c-front.png · img/scale/scale-iml-imdc-dark.png를 아임웹 파일 관리에 올려 주소 교체(JSON-LD image 포함) ② IMDC_LEAFLET 위젯 id 입력 -->\n"
open(out_imweb, 'w', encoding='utf-8', newline='\n').write(head + s)
prev = s.replace('src="img/imd-c-front', 'src="img/imd-c/imd-c-front').replace('"image": "img/', '"image": "img/imd-c/')
prev = ('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>IMD-C 상세 (검토용)</title><style>html,body{margin:0;background:#fff}</style></head><body>\n' + prev + '\n</body></html>\n')
open(out_prev, 'w', encoding='utf-8', newline='\n').write(prev)
print('ok', len(s))
