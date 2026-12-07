"""X1 젠스파크 결과(X1.html) → 아임웹 코드 위젯 본문 + 검토용 미리보기.
사용: python build_imweb.py genspark/01_X1/X1.html imweb/01_X1_코드위젯.html preview/x1.html
"""
import re, sys
src, out_imweb, out_prev = sys.argv[1:4]
s = open(src, encoding='utf-8').read()

# 0. 젠스파크 편집기 흔적 제거
s = re.sub(r'<script[^>]*data-(?:designer2|omelette)-injected[^>]*>.*?</script>\s*', '', s, flags=re.S)
s = re.sub(r'\s(?:data-om-id|data-om-text-id|data-src-ver)="[^"]*"', '', s)
# html/head/body 껍데기가 있으면 본문만 남김 (head 안 style/link는 살림)
if '<body' in s:
    head = re.search(r'<head[^>]*>(.*?)</head>', s, re.S)
    keep = ''
    if head:
        keep = ''.join(re.findall(r'(<link[^>]+fonts[^>]*>|<style.*?</style>)', head.group(1), re.S))
    body = re.search(r'<body[^>]*>(.*)</body>', s, re.S).group(1)
    s = keep + '\n' + body
s = s.strip() + '\n'

# 1. 아임웹 테마 글꼴이 제목을 덮지 않게
guard = ("\n/* Imweb: keep headings off the site theme font */\n"
         "#x1 h1,#x1 h2,#x1 h3,#x1 h4{font-family:'Pretendard Variable',Pretendard,-apple-system,'Apple SD Gothic Neo','Malgun Gothic',sans-serif}\n")
#    사람(170cm) 대비 크기 그림: x1-new.png의 실제 장비 윤곽(위 1.3% ~ 아래 0.1%, 경광등 포함 1,975 mm)에 맞춤
guard += ("/* scale figure: machine outline in x1-new.png = top 1.3% .. bottom 0.1% (1,975 mm); person 170 cm = 84.9% */\n"
          "#x1 .x1-cl-mh{top:1.3%;bottom:.1%}\n"
          "#x1 .x1-cl-person,#x1 .x1-cl-ph{bottom:.1%;height:84.9%}\n"
          "/* contrast: section labels on #0B0B0C use the lighter accent (4.86:1) */\n"
          "#x1 .x1-alt .x1-label{color:var(--x1-acc-text,#E04848)}\n")
s = s.replace('</style>', guard + '</style>', 1)

# 1-b. 실제 크기 비교(종합브로셔 라인 그림, 사람 170cm 기준) — 사양 표 아래
scale_css = ("/* real-size comparison (brochure line art) */\n"
             "#x1 .x1-scale{margin-top:72px;padding-top:48px;border-top:1px solid var(--x1-line);text-align:center}\n"
             "#x1 .x1-scale h3{font-family:var(--x1-kr,inherit);font-size:22px;font-weight:700;margin:0 0 8px;color:var(--x1-fg)}\n"
             "#x1 .x1-scale p{font-size:15px;color:var(--x1-gray);margin:0 0 28px}\n"
             "#x1 .x1-scale img{display:block;width:100%;max-width:440px;height:auto;margin:0 auto}\n"
             "@media (max-width:768px){#x1 .x1-scale{margin-top:48px;padding-top:32px}#x1 .x1-scale img{max-width:100%}}\n")
scale_html = ('      <div class="x1-scale x1-rv">\n'
              '        <h3>실제 크기 비교</h3>\n'
              '        <p>사람 키 170cm 기준</p>\n'
              '        <img src="img/scale/scale-x1-white.png" alt="사람(170cm)과 X1 크기 비교" width="403" height="452" loading="lazy">\n'
              '      </div>\n')
s = s.replace('</style>', scale_css + '</style>', 1)
_m = re.search(r'(</table>\s*</div>\n)(\s*</div>\n\s*</section>\n\s*\n?\s*<!-- 10\. FAQ)', s)
assert _m, 'spec grid end not found'
s = s[:_m.end(1)] + scale_html + s[_m.start(2):]

# 2. 리플렛 링크 → #leaflet (아임웹 파일 버튼 링크로 교체)
s = re.sub(r'href="[^"]*[Ll]eaflet[^"]*\.pdf"(?:\s+download(?:="[^"]*")?)?', 'href="#leaflet"', s)
s = s.replace('href="#" data-x1-leaflet', 'href="#leaflet" data-x1-leaflet')
assert 'href="#" data-x1-leaflet' not in s
leaflet_js = """<script>
(function(){
  /* "#leaflet" 링크를 아임웹 파일 다운로드 버튼의 링크로 바꿈.
     적용할 때: /X1 페이지의 기존 리플렛 버튼 위젯 id를 아래 X1_LEAFLET에 넣고, 그 위젯은 CSS로 숨김. */
  var X1_LEAFLET = '#X1_LEAFLET_WIDGET_ID';
  function x1Leaflet(){
    var src = document.querySelector(X1_LEAFLET + ' a[href]');
    var href = src && src.getAttribute('href');
    if(!href || href === '#' || href.indexOf('javascript') === 0) return false;
    document.querySelectorAll('#x1 a[href="#leaflet"]').forEach(function(a){ a.setAttribute('href', href); });
    return true;
  }
  if(!x1Leaflet()){ var n = 0, t = setInterval(function(){ if(x1Leaflet() || ++n > 20) clearInterval(t); }, 300); }
})();
</script>
"""
if '<script type="application/ld+json">' in s:
    s = s.replace('<script type="application/ld+json">', leaflet_js + '\n<script type="application/ld+json">', 1)
else:
    s += leaflet_js

head = ("<!-- X1 장비 상세 (/X1) — 아임웹 코드 위젯용 본문. 젠스파크 제작(2026-12-04), 구성은 참고 사이트 /ko/platform/x1, 사양은 종합브로셔 KR 2026.10 6쪽.\n"
        "     적용 전 할 일: ① img/… 사진을 아임웹 파일 관리에 올려 주소 교체(JSON-LD image 포함) ② X1_LEAFLET 위젯 id 입력 ③ [확인 필요] 항목 확인 -->\n")
open(out_imweb, 'w', encoding='utf-8', newline='\n').write(head + s)

prev = s.replace('src="img/', 'src="img/x1/').replace('"image": "img/', '"image": "img/x1/').replace("url(img/", "url(img/x1/").replace("url('img/", "url('img/x1/")
prev = prev.replace('img/x1/scale/', 'img/scale/')
prev = ('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>X1 상세 (검토용)</title><style>html,body{margin:0;background:#000}</style></head><body>\n' + prev + '\n</body></html>\n')
open(out_prev, 'w', encoding='utf-8', newline='\n').write(prev)
print('ok', len(s))
