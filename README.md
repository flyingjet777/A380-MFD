<div align="center">

# ✈️ A380 MFD

### A380 FMS Multi-Function Display — 비행 준비 + X-WIND + FAA HOT

**아시아나항공 A380 기장의 비행 전 준비 도구와 계산기를 하나로 묶은 iPad용 PWA**

웹앱: https://flyingjet777.github.io/A380-MFD/

</div>

---

## 🧭 한눈에 보기

| 상단 버튼 | 내용 | 원본 |
|---|---|---|
| ACTIVE | OFP 파싱, INIT, RTE SUMMARY, WX, NOTAM, FUEL&LOAD, STEP ALT/WIND, CABIN BRIEFING | ckpt-prep-stack |
| X-WIND | A380 이륙 측풍·배풍 판정 (`xwind/`) | A380-Xwind |
| FAA HOT | FAA 2026-27 Holdover Time, Kilfrost ABC-S Plus·Dow UCAR FLIGHTGUARD AD-49·Type I (`hot/`) | FAA-HOT |
| MEMO | NOTEPAD / DRAWPAD | ckpt-prep-stack |

이 저장소는 2026-11-26 `ckpt-prep-stack`(2026-07-20 main 기준)을 바탕으로 `A380-Xwind`, `FAA-HOT`를 합쳐 만들었습니다. 원본 세 레포는 수정하지 않았습니다.

---

## 🆕 2027-01-01 업데이트

### FAA HOT — ABC-S Plus LOUT 근거 표시
- DATA 1/3의 LOUT 줄에 `FAA T61`, `INFO 2026-61`을 표시하고, DATA 2/3에 근거를 정리
- FAA HOT Guidelines Winter 2026-2027 Table 61 (high speed): 100/0 −28 °C, 75/25 −14.5 °C, 50/50 −3.5 °C
- 대한항공 INFO 2026-61 (2026-12-31): LOUT −28 °C 인가, −24 °C로 제한하던 기술공지 2025-12R1 삭제. 농도는 적혀 있지 않음
- HOT 수치와 계산은 그대로

---

## 🆕 2026-12-24 업데이트

### FAA HOT — Dow UCAR FLIGHTGUARD AD-49 (Type IV) 추가
- JFK 등에서 쓰는 Dow UCAR™ FLIGHTGUARD™ AD-49를 선택 가능 (L1 순환: ABC-S 100/0 → 75/25 → 50/50 → **AD-49 100/0** → Type I ALUM → COMP)
- 근거: FAA HOT Guidelines Winter 2026-2027 Table 38, Flap/Slat DN은 Adj-38 (76%)
- AD-49는 100/0만 있음 (75/25·50/50은 Dilution Not Applicable). LOUT −26 °C (Table 61, high speed)
- Ice pellets·small hail Allowance Time(Table 56/Adj-55)은 AD-49도 적용 (Table 53 validated)
- DATA 페이지 2쪽: 두 Type IV 유체 정보, Type I UCAR™ PG ADF LOUT 참고값 (Table 58)
- Kilfrost ABC-S Plus 수치와 계산은 그대로

### WX — TAF를 ETA 기준으로 표시
- ETA 시점의 주 기상(FM/BECMG)과 그 시간대에 걸리는 TEMPO/INTER/PROB를 함께 표시
- 8줄이 넘는 TAF는 ▼▼/▲▲로 넘겨 봄

---

## 🆕 2026-12-20 업데이트

### MEL/CDL — 대한항공 OFP 형식 인식
- DISPATCH RELEASE INFORMATION의 MEL 번호 뒤에 기종 표기가 붙어도 MEL로 인식 (대한항공 OFP: `- MEL 23-75-03A_380 : ...`)
- 이전에는 이런 줄을 놓치고 CDL만 표시했음. 이제 MEL/CDL 칸에 모두 표시
- 번호는 `_380`을 떼고 `23-75-03A`처럼 표시. 같은 번호의 항목(L/H, R/H)은 각각 한 줄
- DISPATCH NOTES의 번호 요약 줄은 중복으로 잡지 않음. 기존 아시아나 형식은 그대로 동작

### NOTAM — Claude AI 요약 제거
- FIR NOTAM의 Claude AI 요약 기능을 삭제. FIR NOTAM 탭은 OFP PACKAGE 3 원문을 FIR별로 표시
- NOTAM 기능은 고도화 후 다시 업데이트 예정

---

## 🆕 A380-MFD 통합 이후 변경 (2026-11-26 ~ 11-27)

### 통합
- 쓰이지 않던 POSITION, SEC INDEX 버튼을 **X-WIND**, **FAA HOT** 버튼으로 교체
- 두 계산기는 `xwind/`, `hot/` 폴더에 넣고 MFD 화면 안에 iframe으로 표시 (`renderCalcPage()`)
- `ckpt-prep-stack/Test/`의 실제 OFP PDF 샘플은 공개 저장소라서 제외

### 화면
- **iPad 세로**: 폭에 맞춰 키운 뒤 베젤 높이를 화면 끝까지 늘림 (`--bezel-h`). 가로는 기존 740px 높이
- **X-WIND / FAA HOT 화면**: MSG LIST 숨김(`body.calc-mode`), 계산기를 아래 끝까지 키우고 **위쪽 정렬**
- 계산기 바깥 여백은 MFD에서 볼 때만 줄임 (`fitCalcFrame()`이 iframe에 스타일 주입)

### 홈 화면 앱
- 앱 이름 **A380 MFD** (`manifest.json`, `apple-mobile-web-app-title`, `<title>`)
- 아이콘: MFD 화면 모양, 바깥 테두리 없이 꽉 채움, 화면에 **OZ**(파랑) · **KE**(초록)
- `icon.svg` → `apple-touch-icon.png`(180) · `icon-192.png` · `icon-512.png`

### CKPT/CABIN BRIEFING › SECURITY NOTES (ALERT LEVEL 버튼은 그대로)
- 맨 위에 `- 항공보안 등급 (FOM 12.2.19)` / `"평시" , "관심" , "주의" , "경계" , "심각"`
- `- "2 CREWs RULE" 강조 및 협조 요청` — 따옴표 안은 빨간색(`--text-red`)
- `조종실 앞 CLEAN ZONE 확보,` / `INT 통화 후, CKPT DOOR ENTRY CODE (74#) INPUT.`
- 이미 메모를 저장한 기기에도 위 변경이 **한 번씩만** 적용되도록 처리 (localStorage 플래그 `a380mfd_*`)
- 메모는 `flyingjet777.github.io` 주소 단위로 저장되므로 ckpt-prep-stack 앱과 공유될 수 있음

### FAA HOT (A380-MFD 안의 `hot/`만 해당, 원본 FAA-HOT 레포와 다름)
- `EXPIRES` → **`EXPIRE`** (PL 화면 `AT EXPIRE / 90 MIN`)
- 책임 문구 `THE RESPONSIBILITY FOR THE APPLICATION OF THESE DATA REMAINS WITH THE USER`가 iPad "동작 줄이기" 설정과 관계없이 **항상 한 줄로 한 번 슬라이딩**
- CDU 아래 설명 상자(결과 설명·표 원본·Cautions·Notes)를 CSS로 숨김. 코드는 남아 있어 다시 켤 수 있음
- HOT 수치와 계산 로직은 바꾸지 않음 — `node hot/tests/hot_cases.js` 33개 조건 통과

### X-WIND
- 계산기 파일은 원본과 동일. MFD 안에서 위쪽 정렬만 적용. `cd xwind && npm test` 13개 통과

---

## 📖 OFP 비행 준비 기능 (ckpt-prep-stack에서 이어짐)

ckpt-prep-stack은 Jeppesen Aviator OFP(90+ 페이지 PDF)를 브라우저에서 직접 읽어, A380 운항에 필요한 핵심 정보만 추려 **FMS/MFD 스타일 화면**으로 보여주는 경량 웹앱입니다. 빌드 도구·서버 프레임워크 없이 순수 HTML/CSS/JS로 동작하며, iPad 홈 화면에 추가해 오프라인 PWA로 쓸 수 있습니다.

외부 데이터(METAR·게이트·ATIS)는 조종사가 API 키를 입력할 필요 없이 **공용 프록시 서버**를 통해 투명하게 제공됩니다.

---

## 🚀 주요 기능

### 📄 OFP 스마트 파서
- PDF에서 **FLT NBR · ACFT REG · FROM/TO/ALTN · CRZ FL/TEMP · CI · APMS · ZFW/CG · 연료 · TROPO · TRIP WIND**를 자동 추출·하이라이트
- **PRIMARY 루트** 및 **STEP ALT** 파싱
- **SR(Shear Rate) 터뷸런스 존**을 시간순으로 그룹핑 (LGT→MOD 녹색 / MOD→SVR 적색)
  - REFILE/문서 끝 마커에서 파싱을 중단해 경로 중복·혼입 방지

### 🗺️ RTE SUMMARY — PRIMARY / ALTERNATE RTEs
- **PRIMARY RTEs**: 주 항로 + OFP 내 두 개의 `(FPL-편명-I…)` 블록을 비교해 **"OFP와 ATS PLAN 일치"** 여부 자동 검증
- **ALTERNATE RTEs**: DEST→ALTN 경로(`ROUTE TO ALTN`), **LOLV Equal Time Point**(구간·위경도, 10진 표기), **3% Contingency ERA Validation**, **REFILE FLT PLAN**(구간별 RQRD 연료 + RIF 루트) 통합 표시
- 두 탭 모두 13행 고정 + ▼▼/▲▲ 페이지네이션으로 일관된 레이아웃

### 🌦️ 기상 브리핑 (MET)
- DEP / ARR / ALTN / ENROUTE TAF 표시, **ETD/ETA에 가장 근접한 시간대 블록을 녹색 하이라이트**
- **METAR** 실시간 조회 (VFR/MVFR/IFR/LIFR 색상 배지)
- **D-ATIS** 탭 (DEP/ARR WX 안): 미국 공항은 FAA 공식 D-ATIS, 그 외는 atis.guru 비공식 폴백 (2026-06-30)
- ERA WX는 주요 ETOPS/교체 공항(PHNL 포함)을 필터링

### 🌬️ STEP ALT / CRZ WIND (2026-07-20)
- INIT 버튼 `STEP ALT/WIND` → 내부 탭 `STEP ALT`, `CRZ WIND`
- OFP `WIND AND TEMPERATURE SUMMARY`에서 FL330/350/370/390 WIND/SAT 추출 (`DDD/SSS SAT`)
- 동/서 방향 운항별 고도 세트, 여러 페이지에 걸친 SUMMARY 처리
- 좌표 waypoint를 ARINC 424 규칙으로 정규화 (예: `65N160W=65N60`, `52S160W=52W60`) — `WIND_DATA.md` 참조
- STEP ALT와 고도가 일치하는 셀은 그린, 방향 30°·속도 30 kt·SAT 5 °C 이상 변화는 시안

### 🛂 게이트 조회
- 편명·날짜 기반으로 출발 게이트 조회 (AeroDataBox)
- **GET 버튼을 눌렀을 때만 조회**, 직접 입력도 가능, 값은 받은 그대로 표기 (2026-07-15)

### 🛠️ MEL/CDL
- ACFT IDENT를 OFP 기번으로 표시 (2026-06-27)
- 대한항공 OFP의 `_380` 접미사 MEL 번호 인식 (2026-12-20)

### 🧑‍✈️ CKPT/CABIN BRIEFING (2026-07-01 신설)
- Joint Briefing Item 체크리스트 기반 탭: FLT INFO · WX INFO · SECURITY · EMERG PROC · CREW COORD
- FLT INFO: 편명·기번·게이트·PAX·ETD/ETA(현지시각)·CRZ FL 자동 채움, 운항승무원 이름 입력
- WX INFO: DEP/ARR METAR + OFP SR 기반 예상 난기류 구간
- SECURITY: ALERT LEVEL 버튼 (GREEN · BLUE · YELLOW · ORANGE · RED)
- 탭별 NOTES는 기본 문구가 들어 있고, 고쳐 쓰면 기기에 저장 (`- ` 로 시작하는 줄은 흰색 제목)

### 📋 NOTAM
- OFP NOTAM PACKAGE 1/2/3 파싱, FIR별 분류 (FIR NOTAM은 OFP 원문 표시. Claude AI 요약은 2026-12-20 제거, 추후 재추가 예정)
- *현재 고도화 작업 중 — 각 NOTAM 페이지에 "OFP NOTAM PACKAGE 참고" 안내 표시*

### ⛽ FUEL & LOAD
- 상단 4개 필드 정렬 통일, **TOW** 추가 (2026-06-30)
- PAX NBR을 **비즈니스/이코노미/총원**으로 분리 표시
- **CGO(T)**: 화물 LBS → 톤 자동 환산
- DISPATCH NOTES + **ROUTE FUEL CONSUMPTION STATISTICS** (MEAN/95%/99%, 부호 포함)

### 📝 MEMO
- **NOTEPAD**: 멀티페이지 텍스트 메모
- **DRAWPAD**: 캔버스 자유 필기(색상·펜 굵기·지우개), 멀티페이지
- 기기별 localStorage 저장

---

## 🏗️ 아키텍처

```
┌─────────────────────────────┐         ┌──────────────────────────────────┐
│  PWA (GitHub Pages)          │         │  VPS (IONOS, Docker)               │
│  flyingjet777.github.io      │  HTTPS  │  airbus380cbt.com/ckpt-proxy/      │
│                              │ ──────► │                                    │
│  • app.js (파싱/렌더링)       │         │  ckpt-proxy (Express)              │
│  • pdf.js (클라이언트 파싱)    │         │   ├─ /metar   → aviationweather    │
│  • localStorage (메모)        │         │   ├─ /gate    → AeroDataBox        │
│                              │         │   └─ /atis    → D-ATIS             │
└─────────────────────────────┘         │  비밀 키는 서버 .env 에만 존재         │
                                         └──────────────────────────────────┘
```

- **클라이언트는 API 키를 절대 보유하지 않습니다.** 모든 외부 호출은 프록시를 경유하며, 키는 VPS의 `.env`에만 저장됩니다.
- `aviationweather.gov`는 브라우저 CORS를 막아두어, 프록시(서버-서버 호출)로 우회합니다.

---

## 🛠️ 사용법

1. https://flyingjet777.github.io/A380-MFD/ 를 Safari로 열고 공유 → **홈 화면에 추가** (이름 "A380 MFD"가 자동 입력됨)
2. `ACTIVE/INIT` 화면 우측 상단 **IMPORT**로 OFP PDF 업로드
3. 자동 파싱된 값 확인 — OFP 기준과 일치하면 녹색 하이라이트
4. `RTE SUMMARY` · `DEP/ARR WX` · `STEP ALT/WIND` · `FUEL&LOAD` · `CABIN BRIEFING` 등에서 교차검증
5. 상단 **X-WIND**, **FAA HOT** 버튼으로 계산기 사용

---

## 💻 기술 스택

| 영역 | 사용 기술 |
|---|---|
| 프런트엔드 | 순수 HTML5 / CSS3 / Vanilla JavaScript (빌드 없음) |
| PDF 파싱 | PDF.js (클라이언트 사이드) |
| 프록시 | Node.js · Express · Docker (VPS) |
| 외부 데이터 | aviationweather.gov(METAR) · AeroDataBox(게이트) · D-ATIS |
| 폰트 | Share Tech Mono · Courier Prime (MFD) · B612 / B612 Mono (X-WIND·FAA HOT CDU) |
| 호스팅 | GitHub Pages (PWA) |

---

## 📁 저장소 구조

```
A380-MFD/
├── index.html              # 진입점 / 상단 네비게이션 (ACTIVE · X-WIND · FAA HOT · MEMO)
├── index.css               # FMS/MFD 스타일
├── app.js                  # 전체 로직 (파싱·필터링·렌더링, 계산기 탭 전환)
├── sw.js, manifest.json    # PWA 오프라인 지원, 앱 이름 "A380 MFD"
├── icon.svg                # 홈 화면 아이콘 원본 → apple-touch-icon.png, icon-192/512.png
├── icon-plane.svg          # 아이콘 2안 (A380 일러스트, 미사용)
├── xwind/                  # A380 TO Xwind 계산기 (A380-Xwind 레포 사본)
├── hot/                    # FAA 2026-27 HOT 계산기 (FAA-HOT 레포 사본 + MFD용 수정)
├── proxy/                  # 공용 프록시 서버 소스 (Express + Docker)
├── briefing/               # 브리핑 화면 프로토타입
├── NOTAM_CODE.md           # NOTAM 필터링/표시 규칙
├── WIND_DATA.md            # CRZ WIND / ARINC 424 좌표 규칙
└── WORKNOTE_*.md           # 날짜별 작업노트 (ckpt-prep-stack 시절)
```

---

## 🌿 브랜치·배포

- A380-MFD는 **main 브랜치 하나만** 사용합니다 (2026-11-27 dev 삭제). main에 푸시하면 1~2분 뒤 GitHub Pages에 반영됩니다.
- 배포할 때 캐시 버전을 같이 올립니다: `index.html`의 `app.js?v=`·`index.css?v=`, `sw.js`의 `CACHE_NAME`과 ASSETS 목록.
- 홈 화면 앱은 새 버전을 받으면 자동 새로고침되지만, 아이콘은 지우고 다시 추가해야 바뀝니다.
- `ckpt-prep-stack` 시절에는 `dev` → `main` 머지 방식이었습니다.

---

<div align="center">
<sub>이 도구는 보조 자료입니다. 1차 정보원은 Jeppesen Aviator 공식 OFP·브리핑입니다.</sub>
</div>
