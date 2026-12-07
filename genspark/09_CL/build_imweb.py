import re, sys
src, out_imweb, out_prev = sys.argv[1:4]
s = open(src, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) >= 1, ('missing', old[:60])
    s = s.replace(old, new, 1)

# 0. body only: drop <!DOCTYPE>/<html>/<head>/<body> wrappers, keep <style> + content + scripts
s = re.sub(r'^\s*<!DOCTYPE html>\s*<html[^>]*>\s*<head[^>]*>\s*', '', s)
s = re.sub(r'</head>\s*<body[^>]*>', '\n', s, count=1)
s = re.sub(r'\s*</body>\s*</html>\s*$', '\n', s)
assert '<html' not in s and '<body' not in s and '<head' not in s

# 1. Imweb theme heading font guard + category link style
rep("#cl-line ul,#cl-line ol{list-style:none}",
    "/* Imweb: keep headings off the site theme font */\n#cl-line h1,#cl-line h2,#cl-line h3,#cl-line h4{font-family:var(--cl-kr)}\n#cl-line .cl-hero-title,#cl-line .cl-model h3{font-family:var(--cl-en)}\n#cl-line ul,#cl-line ol{list-style:none}")
rep("</style>",
    "/* product category (PRODUCTS · POST-PROCESSING) */\n#cl-line .cl-hero-eyebrow a{color:inherit}\n#cl-line .cl-hero-eyebrow a:hover{text-decoration:underline}\n</style>")

# 2. sticky bar offset follows Imweb fixed header
rep("transform:translateY(calc(-100% - var(--cl-sticky-top)))",
    "transform:translateY(calc(-100% - var(--cl-bar-off, var(--cl-sticky-top))))")
rep("  function stickyTop(){ return parseFloat(getComputedStyle(root).getPropertyValue('--cl-sticky-top')) || 0; }",
"""  var clHdrSel = '._fixed_header_section, #doz_header_wrap, #doz_header, [class*="fixed_header"], [class*="mobile_header"]', clLastTop = -1;
  function stickyTop(){
    /* follow the Imweb fixed header: lowest bottom edge of a fixed/sticky header element */
    var h = 0;
    document.querySelectorAll(clHdrSel).forEach(function(el){
      if(root.contains(el)) return;
      var cs = getComputedStyle(el); if(cs.position !== 'fixed' && cs.position !== 'sticky') return;
      if(cs.display === 'none' || cs.visibility === 'hidden') return;
      var b = el.getBoundingClientRect(); if(b.height > 0 && b.top <= 1 && b.bottom > h && b.bottom < 260) h = b.bottom;
    });
    h = Math.round(h) || (parseFloat(getComputedStyle(root).getPropertyValue('--cl-sticky-top')) || 0);
    var bb = root.querySelector('.cl-bar-top');
    if(bb && h !== clLastTop){ clLastTop = h; bb.style.top = h + 'px'; bb.style.setProperty('--cl-bar-off', h + 'px'); }
    return h;
  }""")

# 3. category breadcrumb in hero eyebrow
rep('<span class="cl-hero-eyebrow cl-hero-fu">POST-PROCESSING</span>',
    '<span class="cl-hero-eyebrow cl-hero-fu"><a href="/3d-printers">PRODUCTS</a> · POST-PROCESSING</span>')

# 4. JSON-LD image per product (replace with Imweb file URLs after upload)
for k in ['cl300pro', 'cl300h', 'cl800', 'cl1800']:
    rep('"url": "https://carimatec.co.kr/Curing_Machine#%s",' % k,
        '"url": "https://carimatec.co.kr/Curing_Machine#%s",\n      "image": "img/%s.png",' % (k, k))

# 5. 사람(170cm)과 4종 크기 비교 라인 그림 (종합브로셔 261029 원본, 비교표 아래)
rep('<p class="cl-tbl-note cl-rv">단위 mm · 사양은 종합브로셔 2026.10 기준이며 제품 개선을 위해 바뀔 수 있습니다.</p>',
    '<p class="cl-tbl-note cl-rv">단위 mm · 사양은 종합브로셔 2026.10 기준이며 제품 개선을 위해 바뀔 수 있습니다.</p>\n'
    '      <figure class="cl-scale cl-rv">\n'
    '        <h3 class="cl-scale-h">실제 크기 비교</h3>\n'
    '        <img src="img/scale/scale-cl-dark.png" width="1022" height="440" loading="lazy" alt="사람(170cm)과 CL 후경화기 4종 크기 비교">\n'
    '        <figcaption>사람 키 170cm, 책상 높이 72cm 기준</figcaption>\n'
    '      </figure>')
rep("</style>",
    "/* size comparison (person 170cm) */\n#cl-line .cl-scale{margin:72px auto 0;max-width:640px;text-align:center}\n#cl-line .cl-scale-h{font-size:22px;font-weight:700;color:var(--cl-ink);margin-bottom:24px}\n#cl-line .cl-scale img{display:block;width:100%;height:auto}\n#cl-line .cl-scale figcaption{margin-top:14px;font-size:14px;color:var(--cl-sub)}\n@media (max-width:768px){#cl-line .cl-scale{margin-top:48px}#cl-line .cl-scale-h{font-size:18px;margin-bottom:16px}#cl-line .cl-scale figcaption{font-size:12px}}\n</style>")

head = ("<!-- CL 후경화기 라인 상세 (/Curing_Machine) — 아임웹 코드 위젯용 본문. 젠스파크 제작(2026-12-04), 사양은 종합브로셔 KR 2026.10 11쪽.\n"
        "     적용 전 할 일: img/… 사진 4장과 img/scale/scale-cl-dark.png를 아임웹 파일 관리에 올려 주소 교체(JSON-LD image 포함). /CL300Pro 주소는 이 페이지로 연결 검토 -->\n")
open(out_imweb, 'w', encoding='utf-8', newline='\n').write(head + s.strip() + '\n')
prev = re.sub(r'src="img/(cl[^"/]*\.png)"', r'src="img/cl/\1"', s).replace('"image": "img/', '"image": "img/cl/')
prev = ('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>CL 후경화기 상세 (검토용)</title><style>html,body{margin:0;background:#fff}</style></head><body>\n' + prev.strip() + '\n</body></html>\n')
open(out_prev, 'w', encoding='utf-8', newline='\n').write(prev)
print('ok', len(s))
