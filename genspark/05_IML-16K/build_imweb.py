import re, sys
src, out_imweb, out_prev = sys.argv[1:4]
s = open(src, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, ('not unique/missing', s.count(old), old[:60])
    s = s.replace(old, new)

# 0. editor-only attributes
s = re.sub(r'\s+data-screen-label="[^"]*"', '', s)

# 1. Imweb theme heading font guard + category link style
rep("#iml16k a{color:inherit;text-decoration:none}",
    "#iml16k a{color:inherit;text-decoration:none}\n/* Imweb: keep headings off the site theme font */\n#iml16k h1,#iml16k h2,#iml16k h3{font-family:var(--ik-kr);color:inherit}\n#iml16k .ik-hero-title{font-family:var(--ik-en)}\n#iml16k .ik-hero-cat a:hover{color:#fff}")

# 2. sticky bar sits under the Imweb fixed header
rep("#iml16k .ik-bar{position:sticky;top:0;", "#iml16k .ik-bar{position:sticky;top:var(--ik-bar-top,0px);")
rep("""  var bar=root.querySelector('.ik-bar');
  function onScroll(){ if(bar) bar.classList.toggle('ik-is-stuck', bar.getBoundingClientRect().top<=0 && window.pageYOffset>0); }""",
"""  var bar=root.querySelector('.ik-bar');
  var hdrSel='._fixed_header_section, #doz_header_wrap, #doz_header, [class*="fixed_header"], [class*="mobile_header"]', lastTop=-1;
  function headerH(){
    /* follow the Imweb fixed header: lowest bottom edge of a fixed/sticky header element */
    var h=0;
    document.querySelectorAll(hdrSel).forEach(function(el){
      if(root.contains(el)) return;
      var cs=getComputedStyle(el); if(cs.position!=='fixed' && cs.position!=='sticky') return;
      if(cs.display==='none' || cs.visibility==='hidden') return;
      var b=el.getBoundingClientRect(); if(b.height>0 && b.top<=1 && b.bottom>h && b.bottom<260) h=b.bottom;
    });
    h=Math.round(h);
    if(h!==lastTop){ lastTop=h; root.style.setProperty('--ik-bar-top', h+'px'); }
    return h;
  }
  function onScroll(){ var h=headerH(); if(bar) bar.classList.toggle('ik-is-stuck', bar.getBoundingClientRect().top<=h+1 && window.pageYOffset>0); }
  window.addEventListener('resize',onScroll);""")
rep("var bar=root.querySelector('.ik-bar'); var off=bar?bar.offsetHeight:0;",
    "var bar=root.querySelector('.ik-bar'); var off=(bar?bar.offsetHeight:0)+(lastTop>0?lastTop:0);")

# 3. category link
rep('<p class="ik-hero-cat ik-rv">PRODUCTS · DESKTOP</p>',
    '<p class="ik-hero-cat ik-rv"><span><a href="/3d-printers">PRODUCTS</a> · DESKTOP</span></p>')

# 4. leaflet: take the link of the existing Imweb file-download widget
rep("""  var LEAFLET_URL='#';
  root.querySelectorAll('.ik-leaflet').forEach(function(a){a.setAttribute('href',LEAFLET_URL); if(LEAFLET_URL==='#'){a.removeAttribute('download');a.addEventListener('click',function(e){e.preventDefault();});}});""",
"""  /* 적용할 때: /IML 페이지의 기존 리플렛 버튼 위젯 id를 IK_LEAFLET에 넣고, 그 위젯은 CSS로 숨김. 직접 주소를 쓰려면 LEAFLET_URL에 넣음. */
  var IK_LEAFLET='#IML16K_LEAFLET_WIDGET_ID', LEAFLET_URL='';
  var leafs=root.querySelectorAll('.ik-leaflet');
  leafs.forEach(function(a){a.removeAttribute('download');a.addEventListener('click',function(e){ if(a.getAttribute('href')==='#leaflet') e.preventDefault(); });});
  function setLeaflet(){
    var href=LEAFLET_URL;
    if(!href){ var src=document.querySelector(IK_LEAFLET+' a[href]'); href=src&&src.getAttribute('href'); }
    if(!href || href==='#' || href.indexOf('javascript')===0) return false;
    leafs.forEach(function(a){a.setAttribute('href',href);}); return true;
  }
  if(!setLeaflet()){ var ln=0, lt=setInterval(function(){ if(setLeaflet() || ++ln>20) clearInterval(lt); },300); }""")
s = s.replace('class="ik-bar-btn ik-leaflet" href="#" download', 'class="ik-bar-btn ik-leaflet" href="#leaflet"')
s = re.sub(r'(class="[^"]*ik-leaflet[^"]*") href="#" download', r'\1 href="#leaflet"', s)
assert 'href="#" download' not in s

# 5. images from the /78 source design (Downloads/IML 16K_PC.svg, 2026-12-04 user request)
rep("</style>", """/* images from the /78 source design */
@media (min-width:901px){#iml16k .ik-auto-grid{grid-template-columns:.8fr 1.2fr}}
#iml16k .ik-auto-visual::before,#iml16k .ik-auto-visual::after{display:none}
#iml16k .ik-auto-visual img{width:100%;border-radius:12px;filter:none;box-shadow:0 30px 80px rgba(217,102,31,.22)}
#iml16k .ik-resin-img{margin-top:60px;width:100%;border-radius:12px}
#iml16k .ik-system{background:#000}
#iml16k .ik-gs{width:150px;height:auto;border-radius:0;top:-20px}
#iml16k .ik-laptop-img{display:block;margin:70px auto 0;width:100%;max-width:900px}
#iml16k .ik-feat-img{width:100%;border-radius:12px}
@media (max-width:900px){#iml16k .ik-gs{width:110px;height:auto;margin:0 auto 16px}#iml16k .ik-resin-img{margin-top:40px}#iml16k .ik-laptop-img{margin-top:40px}}
</style>""")
rep('<img src="img/iml-16k-new.png" alt="IML-16K 레진 자동 공급 및 교반 시스템" width="715" height="991" loading="lazy">',
    '<img src="img/automation.jpg" alt="레진 자동 공급과 교반 블레이드가 탑재된 IML-16K" width="2000" height="1117" loading="lazy">')
rep('<div class="ik-ph ik-resin-ph ik-rv ik-d2">사진 준비 중</div>',
    '<img class="ik-resin-img ik-rv ik-d2" src="img/resin.jpg" alt="IML-16K와 함께 쓰는 다양한 레진" width="2000" height="1205" loading="lazy">')
rep('<img src="img/iml-16k-front.png" alt="IML-16K 장비 사진" width="712" height="1024" loading="lazy">',
    '<img src="img/spec-machine.png" alt="IML-16K 장비 사진" width="600" height="851" loading="lazy">')
rep('<div class="ik-ph ik-gs ik-rv">GS 인증 마크<br>준비 중</div>',
    '<img class="ik-gs ik-rv" src="img/gs-mark.jpg" alt="GS 인증(Good Software) 마크" width="370" height="330" loading="lazy">')
rep("""    <div class="ik-laptop ik-rv ik-d2">
      <div class="ik-laptop-screen"><div class="ik-ph">사진 준비 중</div></div>
      <div class="ik-laptop-base"></div>
    </div>""",
    '    <img class="ik-laptop-img ik-rv ik-d2" src="img/chub-dashboard.png" alt="C-HUB V2 상태 대시보드 화면" width="1400" height="849" loading="lazy">')
feats = [('chub-remote.jpg', 1060, 530, 'IML-16K와 노트북을 잇는 원격 제어·파일 전송'),
         ('chub-video.jpg', 1396, 856, '빌트인 카메라로 보는 출력 영상'),
         ('chub-history.jpg', 1200, 610, '센서 데이터 차트와 프린팅 이력 화면'),
         ('chub-security.jpg', 1300, 720, '장비 상태와 원격 제어 권한 화면')]
for f, w, h, alt in feats:
    old = '<div class="ik-ph ik-feat-ph ik-rv">사진 준비 중</div>'
    assert old in s
    s = s.replace(old, f'<img class="ik-feat-img ik-rv" src="img/{f}" alt="{alt}" width="{w}" height="{h}" loading="lazy">', 1)
assert '사진 준비 중' not in s

# 6. real-size comparison (person 170cm, desk 72cm) from the brochure line art
rep("</style>", """/* real size comparison */
#iml16k .ik-scale{margin-top:48px;padding-top:36px;border-top:1px solid var(--ik-line)}
#iml16k .ik-scale-t{font-family:var(--ik-en);font-weight:700;font-size:13px;letter-spacing:.2em;color:var(--ik-or);text-transform:uppercase;margin-bottom:8px}
#iml16k .ik-scale-d{font-size:14px;color:var(--ik-sub);margin-bottom:20px}
#iml16k .ik-scale-img{width:100%;max-width:520px;height:auto}
</style>""")
SCALE = """      <div class="ik-scale ik-rv">
        <p class="ik-scale-t">Size Comparison</p>
        <p class="ik-scale-d">실제 크기 비교 · 사람 키 170cm, 책상 높이 72cm 기준</p>
        <img class="ik-scale-img" src="img/scale/scale-iml-imdc-white.png" alt="사람(170cm)과 IML-16K 크기 비교" width="709" height="463" loading="lazy">
      </div>
"""
BTN = '      <div class="ik-btns">\n        <a class="ik-btn ik-btn-or ik-en ik-leaflet"'
rep(BTN, SCALE + BTN)


head = ("<!-- IML-16K 장비 상세 (/IML, 같은 장비 /78) — 아임웹 코드 위젯용 본문. 젠스파크 제작(2026-12-04), 현재 /78 페이지의 틀·무드 + 종합브로셔 KR 2026.10 9쪽 수치.\n"
        "     적용 전 할 일: ① img/… 사진 10장을 아임웹 파일 관리에 올려 주소 교체(JSON-LD image 포함) ② IK_LEAFLET 위젯 id 입력 (사진 10장: 장비 누끼 + /78 원본 디자인 IML 16K_PC.svg) -->\n")
open(out_imweb, 'w', encoding='utf-8', newline='\n').write(head + s)
prev = s.replace('src="img/', 'src="img/iml-16k/').replace('"image": "img/', '"image": "img/iml-16k/')
prev = prev.replace('img/iml-16k/scale/', 'img/scale/')
prev = ('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>IML-16K 상세 (검토용)</title><style>html,body{margin:0;background:#000}</style></head><body>\n' + prev + '\n</body></html>\n')
open(out_prev, 'w', encoding='utf-8', newline='\n').write(prev)
print('ok', len(s))
