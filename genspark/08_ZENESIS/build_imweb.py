import re, sys
src, out_imweb, out_prev = sys.argv[1:4]
s = open(src, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < 1:
        print('skip', old[:50]); return
    s = s.replace(old, new) if count == 0 else s.replace(old, new, count)

# 1. Imweb theme heading font guard + category label css
rep("#zenesis ul,#zenesis ol{list-style:none}",
    "/* Imweb: keep headings off the site theme font */\n#zenesis h1,#zenesis h2,#zenesis h3,#zenesis h4{font-family:var(--zn-kr)}\n#zenesis .zn-hero-title{font-family:var(--zn-en)}\n#zenesis ul,#zenesis ol{list-style:none}")
rep("</style>",
    "/* last wide feature card fills the row (no empty slot) */\n#zenesis .zn-bento>.zn-kc-wide:last-child{grid-column:1/-1}\n/* product category (산업용 · 데스크탑 · 바이오) */\n#zenesis .zn-hero-cat{display:block;font-family:var(--zn-en);font-size:14px;font-weight:600;letter-spacing:.12em;color:var(--zn-accent);text-transform:uppercase;margin-bottom:14px}\n#zenesis .zn-hero-cat a{color:inherit}\n#zenesis .zn-hero-cat a:hover{text-decoration:underline}\n@media (max-width:768px){#zenesis .zn-hero-cat{order:0;padding:0 20px;font-size:12px;margin-bottom:8px}}\n</style>")
# 2. sticky bar offset follows Imweb header
rep("transform:translateY(calc(-100% - var(--zn-sticky-top)))",
    "transform:translateY(calc(-100% - var(--zn-bar-off, var(--zn-sticky-top))))")
rep("  function stickyTop(){ return parseFloat(getComputedStyle(root).getPropertyValue('--zn-sticky-top')) || 0; }",
"""  var znHdrSel = '._fixed_header_section, #doz_header_wrap, #doz_header, [class*="fixed_header"], [class*="mobile_header"]', znLastTop = -1;
  function stickyTop(){
    /* follow the Imweb fixed header: lowest bottom edge of a fixed/sticky header element */
    var h = 0;
    document.querySelectorAll(znHdrSel).forEach(function(el){
      if(root.contains(el)) return;
      var cs = getComputedStyle(el); if(cs.position !== 'fixed' && cs.position !== 'sticky') return;
      if(cs.display === 'none' || cs.visibility === 'hidden') return;
      var b = el.getBoundingClientRect(); if(b.height > 0 && b.top <= 1 && b.bottom > h && b.bottom < 260) h = b.bottom;
    });
    h = Math.round(h) || (parseFloat(getComputedStyle(root).getPropertyValue('--zn-sticky-top')) || 0);
    if(h !== znLastTop){ znLastTop = h; bar.style.top = h + 'px'; bar.style.setProperty('--zn-bar-off', h + 'px'); }
    return h;
  }""")
# 3. category breadcrumb in hero
rep('<h1 class="zn-hero-title zn-hero-fu">ZENESIS</h1>',
    '<p class="zn-hero-cat zn-hero-fu"><a href="/3d-printers">PRODUCTS</a> · BIO</p>\n      <h1 class="zn-hero-title zn-hero-fu">ZENESIS</h1>')
# 4. leaflet links -> #leaflet
s = re.sub(r'href="ZENESIS_Leaflet\.pdf" download="ZENESIS_Leaflet\.pdf"', 'href="#leaflet"', s)
assert 'ZENESIS_Leaflet.pdf' not in s
# 5. JSON-LD image: real Imweb URL after upload
rep('"image": "https://carimatec.co.kr/img/zenesis-front.png",', '"image": "img/zenesis-front.png",')
leaflet_js = """
<script>
(function(){
  /* "#leaflet" 링크를 아임웹 파일 다운로드 버튼의 링크로 바꿈.
     적용할 때: /bioprinting 페이지의 기존 리플렛 버튼 위젯 id를 아래 ZN_LEAFLET에 넣고, 그 위젯은 CSS로 숨김. */
  var ZN_LEAFLET = '#ZENESIS_LEAFLET_WIDGET_ID';
  function znLeaflet(){
    var src = document.querySelector(ZN_LEAFLET + ' a[href]');
    var href = src && src.getAttribute('href');
    if(!href || href === '#' || href.indexOf('javascript') === 0) return false;
    document.querySelectorAll('#zenesis a[href="#leaflet"]').forEach(function(a){ a.setAttribute('href', href); });
    return true;
  }
  if(!znLeaflet()){ var n = 0, t = setInterval(function(){ if(znLeaflet() || ++n > 20) clearInterval(t); }, 300); }
})();
</script>
"""
rep('<script type="application/ld+json">', leaflet_js.strip() + '\n\n<script type="application/ld+json">')
head = "<!-- ZENESIS 장비 상세 (/bioprinting) — 아임웹 코드 위젯용 본문. 젠스파크 제작(2026-12-04), 사양은 종합브로셔 KR 2026.10 10쪽.\n     적용 전 할 일: ① img/… 사진(장비·소모품 3장 + 응용 분야 webp 8장)을 아임웹 파일 관리에 올려 주소 교체(JSON-LD image 포함) ② ZN_LEAFLET 위젯 id 입력 -->\n"
open(out_imweb, 'w', encoding='utf-8', newline='\n').write(head + s)
prev = s.replace('src="img/', 'src="img/zn/').replace('"image": "img/', '"image": "img/zn/').replace('img/zn/scale/','img/scale/')
prev = ('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>ZENESIS 상세 (검토용)</title><style>html,body{margin:0;background:#fff}</style></head><body>\n' + prev + '\n</body></html>\n')
open(out_prev, 'w', encoding='utf-8', newline='\n').write(prev)
print('ok', len(s))
