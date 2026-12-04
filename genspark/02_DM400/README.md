# Handoff: DM400 장비 상세 페이지 (아임웹 `/DM400`)

## Overview
캐리마텍 산업용 대면적 하향식 DLP 3D 프린터 **DM400**의 제품 상세 페이지 본문. 아임웹(Imweb) 코드 위젯에 삽입되는 단일 HTML 조각이며, 사이트 헤더·푸터는 아임웹 것을 사용한다(이 패키지에 포함하지 않음). 기존 완성 페이지 **IML-16K Ultra** 상세 페이지와 동일한 레이아웃·글꼴·간격·모션·sticky 바 구조를 따른다.

## About the Design Files
이 번들의 파일은 **HTML로 만든 디자인 레퍼런스**다. 의도한 모양과 동작을 보여 주는 프로토타입이며, 그대로 복사해 쓰는 프로덕션 코드가 아니다. 작업 목표는 이 디자인을 **대상 환경에서 다시 구현하는 것**이다.
- 대상이 아임웹이면 `DM400.html`은 이미 아임웹 코드 위젯에 바로 붙여 넣을 수 있는 형태(`<html><head><body>` 없음, 외부 라이브러리 없음, 모든 선택자가 `#dm400` 하위로 스코프됨)라서 거의 그대로 쓸 수 있다. 이미지 경로만 아임웹 CDN 주소로 바꾸면 된다.
- 다른 프레임워크(React/Next/Vue 등)로 옮길 경우, 해당 코드베이스의 패턴으로 섹션 컴포넌트를 재구성하고 아래 토큰·수치를 그대로 적용한다.

## 디자인 시스템 관련 주의
사용자 지시에 따라 이 페이지는 **퍼플 디자인 시스템(carimatec 종합브로셔/C-Hub 콘솔 시스템)을 쓰지 않는다**. IML-16K Ultra 제품 페이지 계열의 **다크 + 주황 단일 포인트** 체계를 따른다. 구현 시 퍼플 그라디언트·라이트 캔버스(#F5F6FA)·Inter 폰트로 바꾸지 말 것.

## Fidelity
**High-fidelity.** 최종 색, 타이포, 간격, 인터랙션이 확정된 상태. 픽셀 단위로 재현한다. 단, 사진 6곳은 "사진 준비 중" 자리표시(실제 사진 미수령).

## Content Rules (중요)
- 브리프에 주어진 글과 숫자만 사용. 새 수치나 "세계 최고/최초/최대" 같은 표현을 지어내지 않는다. 모르는 값은 `[확인 필요]`.
- 가격(offers)은 구조화 데이터에 넣지 않는다.

---

## Design Tokens

### Colors (이 외 색 사용 금지)
| 토큰 | 값 | 용도 |
|---|---|---|
| `--dm4-accent` | `#E8401C` | sticky 바 CTA, 주요 버튼, 숫자 단위 강조, 활성 스텝, DM400 막대 |
| accent hover | `#ff5530` | solid 버튼 hover |
| accent deep (그라디언트 시작) | `#b8300f` → `#7a1e0b` | 막대/스펙 바 그라디언트 |
| 배경 | `#000` | 기본 섹션 |
| `--dm4-alt` | `#0B0B0C` | 교차 섹션 배경 |
| 카드 | `#111` / `#0e0e10`, 테두리 `#222` / `#1c1c1f` | 카드 면 |
| `--dm4-text` | `#F5F5F7` | 제목·본문 강조 |
| `--dm4-gray` | `#86868B` | 보조 글자 |
| `--dm4-line` | `#222` | 구분선 |
| 비활성 회색 | `#3a3a3e`, `#4a4a50`, `#5a5a60` | 비활성 스텝·SLA 막대·자리표시 글자 |

### Typography
- 한글: `'Pretendard Variable', Pretendard, -apple-system, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif` (CDN: jsdelivr pretendard v1.3.9 dynamic subset)
- 영문·숫자: `'Montserrat'` 400–800 (Google Fonts)
- `word-break: keep-all`, `-webkit-font-smoothing: antialiased`

| 역할 | PC | 모바일(≤768) |
|---|---|---|
| Hero 제목 (Montserrat 700, -0.02em, 흰→#cfcfd4 세로 그라디언트 텍스트) | 72px / 1.05 | 48px |
| Hero kicker (Montserrat 600, +0.14em, accent) | 14px | 12px |
| Hero 부제 (500) | 21px | 18px |
| Hero 설명 | 17px | 15px |
| 섹션 라벨 (Montserrat 600, UPPERCASE, accent) | 21px | 15px |
| H2 (700, -0.02em, lh 1.2) | 48px | 32px |
| 큰 숫자 (Montserrat 700) | 60px | clamp(28px, 8.6vw, 40px) |
| 숫자 단위 em (600, accent) | 24px | 17px |
| 카드 제목 h3 (600) | 24px | 20px |
| 본문 | 17–21px | 15–17px |
| 자동화 스텝 숫자 | 44px | 32px |
| 스펙 핵심 숫자 | 30px | 19px |

### Spacing / Layout
- 콘텐츠 폭 `max-width: 1200px`, 좌우 패딩 24px (모바일 20px)
- 섹션 패딩 120px 0 (모바일 72px 0), 숫자 섹션 96px (모바일 48px)
- 헤드 블록 아래 56px (모바일 32px)
- 카드 간격 20px (모바일 12px)

### Radius / Shadow
- 큰 카드 24px, 기능 카드 20px, 내부 비주얼 14px, 버튼·배지 999px, 스텝 아이콘 50%
- 그림자 대신 glow: 활성 스텝 `0 0 0 6px rgba(232,64,28,.14), 0 0 24px rgba(232,64,28,.45)`

### Buttons
- 높이 52px(모바일 46px), 패딩 0 28px, 17px/600, radius 999px
- solid: bg accent, hover `#ff5530`
- ghost: 1px `rgba(255,255,255,.4)` 테두리, hover 테두리 #fff + bg `rgba(255,255,255,.08)`

---

## Screens / Sections (위→아래)

모든 섹션은 `<section data-dm4-sec>`. 루트 `<div id="dm400">`, 클래스 접두어 `dm4-`.

0. **Sticky bar** (`.dm4-bar-top`) — fixed, 높이 52px, `rgba(0,0,0,.72)` + `backdrop-filter: saturate(180%) blur(18px)`, 하단 1px `rgba(255,255,255,.08)`. 좌 "DM400"(Montserrat 17/600), 우 "리플렛 다운로드" 텍스트 링크 + "문의하기" solid 소형 버튼(32px) → `/Contact_Us`. 히어로 하단이 지나가면 등장(translateY + opacity, .45s). 아임웹 고정 헤더 아래에 붙도록 헤더 하단 좌표를 자동 감지. ≤420px에서 리플렛 링크 숨김.
1. **Hero** — 100vh(min 980px), 가운데 정렬. kicker "PRODUCTS · INDUSTRIAL DLP" / H1 "DM400" / 부제 / 설명 / 배지 2개("조달청 혁신제품", "산업통상자원부 장관상" — 주황 점 + 30px 필) / CTA 2개 / 제품 사진 `img/dm400-front.png`(819×1024, 투명) 하단 정렬, 높이 min(50vh, …). 사진 아래 주황 radial glow `rgba(232,64,28,.26)`, 바닥 반사(opacity .12, 마스크). 진입: 텍스트 순차 fade-up(.08s 간격), 사진 translateY 40px + scale .96 → 1 (1.6s). 스크롤 시 사진 parallax(0.22배) + scale 최대 1.06 (PC만). 하단 원형 ↓ 버튼 → 숫자 섹션으로 스크롤.
2. **Numbers** — 상단 1px 선, 3열 space-between. 600 개+/일 · 50 개 · 420 × 380 × 400 mm. 뷰 진입 시 카운트업(1.5s, easeOutCubic, 120ms 순차). 모바일: 1열, 각 행 하단 구분선.
3. **Key Features** (alt 배경) — 라벨 "KEY FEATURES", H2 "이 장비는 무엇이 다른가요?". 3×2 카드 그리드(≤1100 2열, ≤768 가로 스와이프 85% 카드 + 점 인디케이터). 카드 = 상단 210px 비주얼 + 영문 라벨 + 제목 + 설명. 비주얼 애니메이션(카드가 50% 보이면 `.dm4-act`):
   - S-BAT: 어긋난 두 엔진 사각형이 정렬·중첩, 하단 광량 바가 불균일→균일 주황
   - Dual 4K: 두 4K 그리드 패널 순차 점등 + 치수선 "420 × 380 × 400 mm · 100 µm"
   - 하향식: 위 광원에서 빔(깜빡임), 플랫폼이 내려가며 조형물이 자람
   - 소재: 칩 4개(Rubber-Like, 실리콘 = 주황 강조 / 고강도, 내열) 순차 등장
   - 자동 후처리: 제거→세척→경화→건조→수집 5노드 450ms 간격 점등 + 진행선
   - 치과 전용: 10×5 치아 셀 50개 순차 점등 + "n / 50" 카운터, "H200" 라벨
   - 카드 hover: 테두리 accent, translateY(-4px)
4. **후처리 자동화 — 덴탈** (핵심) — 라벨 "POST-PROCESSING AUTOMATION · DENTAL", H2 "출력부터 수집까지 / 24시간 연속 생산". 4fr/8fr 그리드: 좌 자동화 라인 사진 자리("사진 준비 중"), 우 흐름 카드(#111, 24px radius). 카드 상단 "WORKFLOW" / "단위: 분 · 1회 치아 모델 50개". 6스텝 가로: 64px 원형 아이콘 + 44px 숫자(분) + 이름 — 100 출력 / 5 제거 / 10 세척 / 15 수중 경화 / 5 건조 / 1 수집. 아래 묶음 브래킷 3개(1fr / 4fr / 1fr): DM400 프린터=출력 / 자동 후처리 · 세척–UV경화–건조 = 제거·세척·수중 경화·건조 / 자동 수집=수집. **스크롤 연동**: 스텝 블록 중심이 뷰포트 85%→45% 구간을 지날 때 0~5번 스텝이 차례로 켜지고 진행선이 채워짐; 묶음은 해당 마지막 스텝이 켜지면 활성. ≤1100: 1열(사진 16:7). ≤768: 스텝 세로 리스트(아이콘·숫자·이름 3열), 진행선 세로, 묶음은 테두리 박스 리스트.
5. **DLP vs SLA** (alt) — "PRINT TIME 도어 홀더 420개 출력 기준 (DM400)". 가로 막대 2개: DLP 1.5 h(주황 그라디언트, 길이 1.5/8), SLA 8 h(#4a4a50, 전체). 진입 시 폭 애니메이션(DLP 1.6s, SLA 2.4s), 값 뒤늦게 fade-in. 하단 문구 "면 전체를 한 번에 조형하는 DLP는 점(Spot) 조형 방식인 SLA보다 최소 2~5배 빠릅니다." (뒷부분 굵게 흰색).
6. **출력 사례** — 6열 그리드: 첫 2장 span 3(16:9), 나머지 3장 span 2(4:3). 전부 자리표시. 카드 하단: 제목 + 개수(주황 Montserrat) / 우측 회색 보조: 드론 프레임 11개·1회 출력 / 비행기 팔걸이 5개·1회 출력 / 치아 모델 58개·1회 출력 / 안경 86개·1회 출력 / 엔진 커버·자동차. 모바일: 2열, 첫 카드 전체폭.
7. **크기 감 잡기** (alt) — 5fr/7fr. 좌: 닫힌 정면 사진 `img/dm400-closed.png`(623×1024) 대형 + 캡션 필 "DM400 · 1,010 × 1,134 × 1,930 mm". 우 위: SVG 선 그림 — 170 cm 사람 실루엣(회색) 옆 DM400 외형(주황 선, 높이 비율 1930:1700 유지), stroke-dashoffset 드로잉 후 치수 라벨 fade-in. 우 아래: 빌드 높이 가로 막대(최대 500 기준 82%): X1 500 · DM400 400(주황) · DM4K Ultra 400 · IML-16K Ultra 400 · DM4K 350 · IML-16K 200 · IMD-C 140 · ZENESIS 100 mm, 80ms 순차 성장.
8. **Specification** — 주황 그라디언트 바 "SPECIFICATION". 핵심 4칸(420 × 380 × 400 mm · 100 µm · Dual 4K · 385 / 405 nm), 카운트업. 아래 아코디언 "전체 사양 보기" (원형 +/− 아이콘, 열리면 accent 배경·180° 회전, `grid-template-rows 0fr→1fr` .6s). **HTML `<table>`** (이미지 금지): 출력 영역 420 × 380 × 400 mm (치과 전용 H200) / 해상도·픽셀 크기 Dual 4K DLP · 100 µm / 레이어 두께 30 – 150 µm / 엔진 광원 385 or 405 nm UV LED / 방식 DLP · 하향식 / 크기 1,010 × 1,134 × 1,930 mm / 무게 1,000 kg / 전기 사양 AC100-240V 50-60Hz 20A / 소프트웨어 CARIMA Slicer V2 · ChituBox Pro (옵션) / 자동 후처리 장치 옵션. 모바일: 핵심 4칸 2×2 카드.
9. **함께 쓰는 것** (alt) — 2열 링크 카드: 소프트웨어 / CARIMA Slicer V2 → `/Carimatec_Slicer_V2`; 대형 출력물 후경화 / CL 라인 후경화기 → `/Curing_Machine`. 우측 44px 원형 화살표, hover 시 accent 채움 + 4px 이동.
10. **End CTA** — 가운데 H2 "DM400"(선택 사항, 요청 외 추가 — 제거 가능), [Download Leaflet ↓](solid) [문의하기](ghost). 모바일 전체폭 세로.

## Interactions & Behavior
- 공통 reveal: `.dm4-rv` opacity 0 + translateY(36px) → 표시(.9s, cubic-bezier(.2,.7,.2,1)), 섹션 내 0.1s 순차. IntersectionObserver threshold .12.
- `prefers-reduced-motion: reduce` → 루트에 `.dm4-rm`, 모든 transition/animation 제거, 최종 상태 즉시 표시.
- 리플렛 링크: 모든 리플렛 버튼은 `data-dm4-leaflet` + `href="#leaflet"`. 스크립트 상단 `DM4_LEAFLET_WIDGET`에 아임웹 파일 다운로드 위젯 ID를 넣으면 그 위젯을 숨기고 링크를 자동 교체. **[확인 필요: 위젯 ID / 리플렛 파일]**
- 외부 라이브러리 없음, 바닐라 JS 1개 IIFE.

## State
정적 페이지. 클라이언트 상태: sticky 표시 여부, 자동화 활성 스텝 인덱스(-1~5), 아코디언 열림, 모바일 스와이프 현재 카드. 데이터 fetch 없음.

## SEO
본문 맨 아래 `<script type="application/ld+json">` Product: name DM400, brand 캐리마텍, manufacturer ㈜캐리마텍, category 산업용 DLP 3D 프린터, url https://carimatec.co.kr/DM400, image img/dm400-front.png(배포 시 절대 URL로 교체 권장), description=히어로 부제, 사양 10개를 additionalProperty로. offers 없음.

## Assets
| 파일 | 크기 | 용도 |
|---|---|---|
| `img/dm400-front.png` | 819×1024, 투명 PNG | 히어로 (뚜껑 열린 정면, 붉은 내부 조명) |
| `img/dm400-closed.png` | 623×1024, 투명 PNG | 크기 감 잡기 섹션 |
| 자리표시 6곳 | — | 자동화 라인 사진 1, 출력 사례 5 → 사진 수령 후 교체 |
아이콘은 인라인 SVG 라인 아이콘(stroke 1.8). 폰트는 CDN(@import).

## Files
- `DM400.html` — **배포용 본문 조각**(아임웹 코드 위젯에 붙여 넣기)
- `DM400 Preview.html` — 로컬 확인용 래퍼(`<html><body>` 포함)
- `src/dm4-1-style.html`, `src/dm4-2-style.html` — CSS(공통·히어로·기능 / 자동화 이후·반응형)
- `src/dm4-3-body.html` — 마크업
- `src/dm4-4-script.html` — JS + 리플렛 연결 + JSON-LD
- `DM400.html` = 위 4개를 순서대로 이어 붙인 결과물

## Open Items
- 리플렛 다운로드 링크/위젯 ID [확인 필요]
- 이미지 CDN 경로 교체
- 사진 6장 수령
- End CTA 섹션의 "DM400" 제목 유지 여부
