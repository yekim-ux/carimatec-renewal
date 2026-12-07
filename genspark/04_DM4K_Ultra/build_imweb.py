import sys
src, out_imweb, out_prev = sys.argv[1:4]
s = open(src, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, ('count', s.count(old), old[:60])
    s = s.replace(old, new)

# 1. "PRODUCTS" in hero eyebrow -> product list page
rep('PRODUCTS · INDUSTRIAL DLP · <b>ELASTOMER</b>',
    '<a href="/3d-printers" style="color:inherit">PRODUCTS</a> · INDUSTRIAL DLP · <b>ELASTOMER</b>')
# 2. leaflet: fall back to the Imweb file-download widget on /82 when DMU_LEAFLET is empty
rep("  if(DMU_LEAFLET) $$('[data-dmu-leaflet]')",
"""  /* 아임웹 적용 때: /82 페이지의 기존 리플렛 버튼 위젯 id를 넣으면 그 링크를 씀 (위젯은 CSS로 숨김) */
  var DMU_LEAFLET_WIDGET = '#DM4K_ULTRA_LEAFLET_WIDGET_ID';
  if(!DMU_LEAFLET){ try{ var w = document.querySelector(DMU_LEAFLET_WIDGET + ' a[href]'); var wh = w && w.getAttribute('href'); if(wh && wh !== '#' && wh.indexOf('javascript') !== 0) DMU_LEAFLET = wh; }catch(e){} }
  if(DMU_LEAFLET) $$('[data-dmu-leaflet]')""")
# 3. real-size comparison line art from the brochure (person 170cm vs DM4K Ultra), near the spec table
rep("""          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 8. WORKS WITH -->""",
"""          </div>
        </div>
      </div>
      <figure class="dmu-scalefig dmu-rv">
        <figcaption><span class="dmu-label">Real size</span><b>실제 크기 비교</b><span>사람 키 170cm 기준 · 장비 크기 750 × 547 × 1,700 mm</span></figcaption>
        <img src="img/scale/scale-dm4k-white.png" alt="사람(170cm)과 DM4K Ultra 크기 비교" width="598" height="471" loading="lazy">
      </figure>
    </div>
  </section>

  <!-- 8. WORKS WITH -->""")
rep("</style>",
"""/* real-size comparison (brochure line art) */
#dm4k-ultra .dmu-scalefig{margin:56px 0 0;display:grid;grid-template-columns:1fr minmax(0,440px);gap:48px;align-items:center;padding-top:48px;border-top:1px solid var(--dmu-line)}
#dm4k-ultra .dmu-scalefig figcaption b{display:block;font-size:28px;font-weight:700;color:var(--dmu-fg);margin:10px 0 8px}
#dm4k-ultra .dmu-scalefig figcaption > span:last-child{display:block;font-size:16px;color:var(--dmu-gray)}
#dm4k-ultra .dmu-scalefig img{width:100%;max-width:440px;height:auto;justify-self:end}
@media (max-width:768px){#dm4k-ultra .dmu-scalefig{grid-template-columns:1fr;gap:20px;margin-top:36px;padding-top:32px}#dm4k-ultra .dmu-scalefig figcaption b{font-size:22px}#dm4k-ultra .dmu-scalefig figcaption > span:last-child{font-size:14px}#dm4k-ultra .dmu-scalefig img{max-width:100%;justify-self:center}}
</style>""")
assert 'e8401c' not in s.lower()

head = ("<!-- DM4K Ultra 장비 상세 (/82) — 아임웹 코드 위젯용 본문. 젠스파크 제작(2026-12-04), 사양은 종합브로셔 KR 2026.10 8쪽, 탄성 소재 값은 5쪽.\n"
        "     포인트 색: 장비 유리색 #D27D4B (hover #B15F2F) — CSS 변수 --dmu-accent 에 모음.\n"
        "     적용 전 할 일: ① img/dm4k-ultra-front.png 를 아임웹 파일 관리에 올려 주소 교체(JSON-LD image 포함)\n"
        "                  ② 리플렛: DMU_LEAFLET 에 파일 주소 또는 DMU_LEAFLET_WIDGET 에 기존 위젯 id ③ 출력 사례 사진 2장 ④ img/scale/scale-dm4k-white.png(크기 비교 선 그림)도 업로드 -->\n")
open(out_imweb, 'w', encoding='utf-8', newline='\n').write(head + s)
prev = s.replace('img/dm4k-ultra-front.png', 'img/dm4k-ultra/dm4k-ultra-front.png')
prev = ('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>DM4K Ultra 상세 (검토용)</title><style>html,body{margin:0;background:#000}</style></head><body>\n' + prev + '\n</body></html>\n')
open(out_prev, 'w', encoding='utf-8', newline='\n').write(prev)
print('ok', len(s))
