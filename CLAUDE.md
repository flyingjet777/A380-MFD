# A380-MFD — Claude Code 작업 인수인계

> 최종 갱신: 2026-12-17 · 이 저장소는 ckpt-prep-stack(2026-07-20 main)에 A380-Xwind, FAA-HOT 계산기를 합친 통합 앱입니다.
> 아래 §0이 현재 상태이고, §1 이하는 ckpt-prep-stack 시절의 인수인계 기록입니다 (경로·브랜치·캐시 버전은 §0이 우선).

## 0. A380-MFD 현재 상태 (먼저 읽기)

| 항목 | 내용 |
|---|---|
| 저장소 | github.com/flyingjet777/A380-MFD (Public) |
| 웹앱 | https://flyingjet777.github.io/A380-MFD/ (GitHub Pages, main / root) |
| 브랜치 | **main 하나만 사용** (dev는 2026-11-27 삭제) |
| 홈 화면 | 이름 "A380 MFD", 아이콘 `icon.svg` → PNG 3종 |
| 캐시 버전 | `app.js?v=122`, `index.css?v=64`, service worker `a380-mfd-v70` (2026-12-24 feat/hot-ad49 기준, 배포마다 함께 올릴 것) |

### 구조
- 상단 버튼: ACTIVE · **X-WIND**(`#btn-xwind`) · **FAA HOT**(`#btn-hot`) · MEMO
- `renderCalcPage(key)`가 `xwind/index.html` 또는 `hot/index.html`을 iframe으로 띄움. `fitCalcFrame()`이 iframe 안에 여백 축소·위쪽 정렬 스타일 주입
- 계산기 화면에서는 `body.calc-mode`로 MSG LIST 숨김. ACTIVE/MEMO로 가면 `exitCalcMode()`
- iPad 세로: `adjustBezelScale()`이 `--bezel-h`로 베젤 높이를 화면 끝까지 늘림

### 기장님 확정 사항 (임의 변경 금지)
- 원본 세 레포(ckpt-prep-stack, A380-Xwind, FAA-HOT)는 건드리지 않음
- SECURITY NOTES: `- 항공보안 등급 (FOM 12.2.19)` / `"평시" , "관심" , "주의" , "경계" , "심각"`, `- "2 CREWs RULE" 강조 및 협조 요청`(따옴표 안 빨강), CLEAN ZONE 줄과 `INT 통화 후, CKPT DOOR ENTRY CODE (74#) INPUT.` 두 줄 분리. ALERT LEVEL 버튼은 그대로
- 출입 코드 74#는 공개 레포에 올리는 것을 기장님이 확인함 (개인 EFB 사용)
- 저장된 노트 이전은 `a380mfd_*` localStorage 플래그로 한 번만 실행. 같은 방식으로 추가할 것
- `hot/`은 원본 FAA-HOT과 다름: 라벨 `EXPIRE`, 책임 문구 항상 한 줄 슬라이딩(동작 줄이기 무시), CDU 아래 `.ref` 설명 상자 숨김. HOT 수치·로직은 변경 금지
- `xwind/`는 원본과 파일 동일 유지

### HOT에 AD-49 추가 (2026-12-24, 브랜치 feat/hot-ad49)
- 기장님 요청(JFK COAD04/26의 제빙액)으로 `hot/`에 Dow UCAR FLIGHTGUARD AD-49 Type IV 추가: Table 38·Adj-38, PG, 100/0만, LOUT −26 °C. L1 순환: ABC-S 100/0 → 75/25 → 50/50 → AD-49 100/0 → Type I ALUM → COMP
- ABC-S Plus 수치·로직은 그대로. DATA 페이지는 2쪽(R6 MORE>, L6 RETURN)
- 데이터: `hot/data/ad49_data.json` (`hot/tools/t4parse.py`로 -layout 텍스트에서 추출)
- 캐시: service worker `a380-mfd-v70`

### MEL/CDL 파싱 (2026-12-20)
- `parseMelCdlItems()`가 DISPATCH RELEASE의 MEL/CDL 줄을 읽음. 대한항공 OFP의 `- MEL 23-75-03A_380 :` 형식 지원(표시 번호에서 `_380` 제거). 실제 OFP는 공개 레포에 넣지 않음

### NOTAM AI 요약 제거 (2026-12-20)
- 기장님 요청으로 Claude API 호출 제거: app.js `callFirNotamAiSummary()` 삭제, FIR NOTAM 탭은 PACKAGE 3 원문 표시. `proxy/server.js`의 `/notam-summary` 라우트와 `ANTHROPIC_API_KEY` 삭제
- 배포된 VPS 프록시는 재배포 전까지 예전 코드 그대로. VPS `.env`의 `ANTHROPIC_API_KEY` 삭제와 Anthropic 콘솔 키 폐기는 기장님이 직접
- §1 이하의 AI 요약·Anthropic 관련 기록은 과거 기록임

### 작업 방식
- `hot/` 수정: `hot/src/template.html` 고친 뒤 `python3 hot/src/build.py` → `node hot/tests/hot_cases.js` ("fail 0")
- `xwind/` 수정: `python3 xwind/tools/build.py` → `cd xwind && npm test`
- 확인: `python3 -m http.server 8080` 후 iPad 크기(820×1180)로 보기 → main에 푸시

---

# (이전 기록) ckpt-prep-stack 인수인계

> 작성일: 2026-06-25 (최종 갱신: 2026-07-20 — CRZ WIND 기능 추가 및 main 반영)

---

## 1. 프로젝트 개요

| 항목 | 내용 |
|---|---|
| 프로젝트명 | ckpt-prep-stack |
| 형태 | PWA (Progressive Web App) |
| 목적 | 아시아나항공 A380 기장의 비행 전 준비 자동화 |
| 호스팅 | GitHub Pages |
| 저장소 | github.com/flyingjet777/ckpt-prep-stack |
| 로컬 경로 | ~/Documents/AI_coding/github/ckpt-prep-stack |
| 브랜치 전략 | dev → 로컬 테스트 → main merge |
| 최신 커밋(dev) | 56207c4 (fix: SR 파싱 REFILE/END OF JEPPESEN 이후 구간 차단) |
| 사용자 | 조 기장 본인 + 다른 파일럿들도 사용 중 |

---

## 2. 현재 구현된 기능 (커밋 e70a111 기준)

### ① FIR NOTAM 탭
- OFP PACKAGE 3 파싱 함수: `extractNotamPackage3()`
- `[FIR]` 섹션별 분류: RKRR / RJJJ / KZAK / KZOA / KZLA
- AI 요약 함수: `callFirNotamAiSummary()`
  - Claude Sonnet 4.6 호출
  - 심각도 순 한국어 요약 출력
  - Anthropic API key는 localStorage 관리

### ② METAR 표시
- 소스: aviationweather.gov (API key 불필요)
- 캐시: 15분 (localStorage)
- 자동 갱신: OFP import 시 + WX 탭 진입 시
- 색상 배지: VFR(초록) / MVFR(파랑) / IFR(빨강) / LIFR(보라)

### ③ 게이트 조회
- API: AeroDataBox RapidAPI (FIDS endpoint)
- 요금: Tier 2, ~2 units/request, 무료 Basic 월 300회
- 표시 위치: INIT 페이지
- **✅ 완료** — `getOrAskAeroDataBoxKey()`로 localStorage에 키 저장, `fetchGate()`로 조회.
  실제 키로 동작 테스트 완료 (OZ202/AAR224 둘 다 ICAO/IATA 콜사인 모두 정상 응답,
  ETD 최근접 항편 선택 로직 정상)

---

## 3. OFP 파서 핵심 스펙

### 기본 규칙
- **PDF 최초 6페이지만 파싱** (Jeppesen Aviator OFP는 90페이지 이상)
- 아시아나 CFP 포맷 기준

### 파싱 대상 필드
| 필드 | 파싱 방법 |
|---|---|
| CRZ FL | `2ND-$` 이후 값 + 2,000ft 규칙 적용 |
| CI | 직접 추출 |
| APMS | 직접 추출 |
| ZFW CG | 직접 추출 |
| 연료 | 단위: Klbs |
| RAMP OUT | 직접 추출 |
| Wind/Temp | 항로 테이블에서 추출 |

---

## 4. ✅ SR 파싱 버그 — 수정 완료 (2026-06-25, 커밋 56207c4)

### 증상
```
AT FIR / 57N60  SR 06  TIME 04+14 / 04+48
AT ALUFF        SR 04  TIME 05+49
...
AT ENVOP        SR 05  TIME 00+14    ← 이상한 값 삽입
AT FIR / 57N60  SR 06  TIME 04+14   ← 전체 경로 중복 시작
...
```
전체 경로가 두 번 반복되고, REFILE 루트가 중간에 혼입됨.

### 원인 (3가지)

**버그 ①** — 6페이지 제한이 SR 파싱 함수에 미적용  
- OFP PDF 페이지 88-95에 메인 CFP 완전 복사본이 재수록됨
- 메인 OFP 파서는 6페이지 제한이 있지만 **SR 파싱 함수에는 동일 제한 없음**
- 결과: 복사본까지 읽어 전체 경로 2회 출력

**버그 ②** — REFILE 섹션 루트가 메인 루트에 혼입  
- OFP 구조:
  ```
  [페이지 2-5]  메인 루트 테이블 (KLAX→RKSI)
  [페이지 7-8]  REFILE 루트 (ADNAP→RJTT, ZT 00:00 기준 독립 테이블)
  ```
- 파서가 REFILE 구간(ADNAP→ALGES→ENVOP→...→RJTT)을 메인 루트에 이어 붙임
- `ENVOP SR05 TIME 00+14` 같은 이상한 값이 혼입되는 원인

**버그 ③** — 시간 역순 발생 (KAMSA 11+33 → ADNAP 10+08)  
- REFILE 섹션의 ADNAP이 메인 루트 ADNAP과 혼동
- SR 그룹핑 로직이 시간 순서를 역행하는 묶음 생성

### 적용된 수정 (app.js:4308 근처, 메인 루트/터뷸런스 SR 파싱 루프)

```javascript
const lines = fullText.split('\n');
for (let i = 0; i < lines.length; i++) {
    const lineStr = lines[i].trim();
    // REFILE 섹션/문서 끝 이후로는 메인 루트가 아니므로 중단
    if (
        lineStr.includes('REFILE FLT PLAN') ||
        lineStr.includes('END OF JEPPESEN') ||
        lineStr.includes('ROUTE TO ALTN')
    ) {
        break;
    }
    // ... 기존 파싱 로직
}
```

> 참고: 실제 코드에는 6페이지 제한 자체가 없고 PDF 전체 페이지를 `fullText`로
> 합쳐서 순차 처리하는 구조였음. `ROUTE TO ALTN`이 메인 루트 테이블 종료 직후
> (목적지 도착 직후) 정확히 나타나는 마커라서, 이 지점에서 break하면 REFILE
> 섹션과 후반부(88p~) CFP 복사본이 자연스럽게 모두 차단됨.

### 검증 결과 (Test/ImportantFile-6.pdf, AAR224 RKSI/KJFK, 112페이지)
- 수정 전: 134개 웨이포인트 (경로 2회 중복)
- 수정 후: 67개 웨이포인트 (EGOBA → ... → VADDR, 1회만 정상 추출)

---

## 5. 작업 완료 현황 (2026-06-25)

| 순위 | 작업 | 상태 |
|---|---|---|
| 1 | **SR 버그 수정** | ✅ 완료 — 커밋 56207c4 |
| 2 | **AeroDataBox RapidAPI 키 설정** | ✅ 완료 — 코드 자체는 기존에 구현되어 있었음(localStorage 기반 prompt), 실키로 동작 검증 완료 |
| 3 | **실제 OFP 전체 기능 테스트** | ✅ 완료 — METAR(RKSI/KJFK/KBOS), 게이트(AAR224), FIR NOTAM PACKAGE 3(11개 FIR: RKRR/RJJJ/PAZA/CZVR/CZEG/CZWG/KZMP/CZYZ/KZOB/KZBW/KZNY) 전부 실데이터로 검증 |

### 다음 세션 참고
- FIR NOTAM AI 요약([app.js:1014](app.js:1014))이 PACKAGE 3 원문 전체(이 테스트 PDF 기준 약 5.9만자)를
  통째로 Claude API에 보내는 구조 — 토큰 비용 최적화 여지 있음 (우선순위 낮음, 필요 시 검토)

---

## 6. API 및 인프라

| 항목 | 내용 |
|---|---|
| Anthropic API | Pay-per-token (Pro 구독과 별도), ~$0.01-0.02/비행 |
| 모델 | claude-sonnet-4-6 |
| API Key 관리 | localStorage (앱 내 설정 화면) |
| AeroDataBox | RapidAPI, Basic 무료 플랜 |
| aviationweather.gov | 무료, API key 불필요 |
| VPS | IONOS 74.208.16.254 (Ubuntu 24.04) — 별도 프로젝트, ckpt-prep-stack과 무관 |

---

## 7. 코딩 환경

| 항목 | 내용 |
|---|---|
| 주 개발 머신 | MacBook Pro M1 Pro 16GB |
| 터미널 | Warp |
| Claude Code | Pro 플랜 (flyingjet@mac.com) |
| 로컬 경로 | ~/Documents/AI_coding/github/ckpt-prep-stack |
| 보조 도구 | opencode v1.14.31 (Xiaomi MiMo API) |

---

## 8. OFP 포맷 참고 — 섹션 구조

```
[페이지 1]     표지
[페이지 2-5]   메인 CFP (연료, 루트 테이블, 서명란)  ← 파싱 대상
[페이지 5]     FPL 복사본
[가변 페이지]  Wind/Temp Summary (OFP에 따라 여러 페이지로 이어질 수 있음)
[페이지 7-8]   REFILE FLT PLAN (ADNAP→RJTT)         ← break 필요
[가변 위치]    END OF JEPPESEN DATAPLAN              ← break 필요
[페이지 9-10]  ATS FPL 사본
[페이지 11]    VAG 화산재 차트
[페이지 12-17] Dispatch Release, Weather Briefing
[페이지 18-24] 기상 차트 (Wind/Temp, SigWx, ASC, Cross Section)
[페이지 25-34] NOTAM Package 1
[페이지 35-63] NOTAM Package 2
[페이지 64-86] NOTAM Package 3                      ← FIR NOTAM 파싱 대상
[페이지 87]    OFP 주요 변경사항 안내
[페이지 88-96] 메인 CFP 완전 복사본                  ← 6페이지 제한으로 차단
[페이지 97-98] TDM Track 정보
```

---

## 9. 2026-07-20 CRZ WIND 기능 추가

- 메인 INIT 버튼: `STEP ALT/WIND`
- STEP ALT 내부 탭: `STEP ALT`, `CRZ WIND`
- OFP의 `START OF WIND AND TEMPERATURE SUMMARY` 구간에서 FL330/350/370/390 WIND/SAT 추출
- 표시 형식: `DDD/SSS SAT`, CMP는 표시하지 않음
- PDF IMPORT마다 WIND DATA를 새로 파싱하고, reset 시 이전 데이터를 삭제
- OFP 노선명과 관계없이 summary 제목을 인식하며, 3~5글자 및 좌표 waypoint를 처리
- 좌표 표기 정규화: `65N160W=65N60`, `37N170E=37E70`, `37N180E=37E80`
- ARINC 424 WGS84 사분면 규칙은 `WIND_DATA.md`의 참조표와 `normalizeWaypointCoordinate()`를 함께 확인할 것
- `52S160W`는 `52W60`으로 정규화
- STEP ALT waypoint와 고도가 일치하는 CRZ WIND 고도 셀은 그린색
- 그 외 WIND 색상 규칙: 방향 30° 이상, 속도 30kt 이상, SAT 5°C 이상 변화 시 시안색; 범위 내는 흰색
- 방향/속도/SAT 기준값은 각각 독립적으로 갱신
- CRZ WIND는 10개 waypoint 단위로 표시하며 위/아래 버튼과 RETURN 버튼 유지
- 하단 `WIND/SAT · OFP DEP TO DEST` 문구는 IMPORT한 출발/도착 공항을 표시
- 작업 문서: `WIND_DATA.md`, 상세 인수인계: `WORKNOTE_2026-07-20.md`

### 현재 커밋 상태

- `dev`와 `main`: ARINC 424 정규화 및 `52S160W=52W60` 수정이 반영된 최신 병합 커밋 사용
- 인수인계 문서: `WORKNOTE_2026-07-20.md`

### 2026-07-20 최종 코드 검토

- `app.js` 문법 검사 및 `git diff --check` 통과
- WIND sample 하드코딩 제거; PDF IMPORT 결과만 사용
- TAF 반환값에 WIND 중복 제거 로직이 섞이지 않도록 분리 확인
- 최신 WIND 파서는 첫 SUMMARY부터 `DISPATCH RELEASE INFORMATION` 이전까지만 읽음
- 동쪽/서쪽 운항별 고도 세트와 페이지 경계 처리를 반영
- 정적 파일 캐시 버전: `app.js?v=94`, service worker `a380-mfd-v37`

## 10. 작업 시 주의사항

- 아시아나항공은 **중동 노선 운항하지 않음** — 관련 내용 추가 금지
- NOTAM 브리핑 기준: **Code F (A380) 해당 항목만** 필터링
- 예비공항 기준: 활주로 폭 **60m(197ft) 이상** + 길이 적합
- ETO와 NOTAM 유효시간 **교차검증** 후 실제 영향 있는 항목만 정리

---

*이 파일을 Claude Code 세션 시작 시 먼저 읽으면 컨텍스트 파악 완료*
