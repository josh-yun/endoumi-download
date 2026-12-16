# 엔도우미 제품 홈페이지

엔도우미 제품 소개와 설치 파일, 제품 소개서를 제공하는 GitHub Pages 저장소입니다.

- 제품 홈페이지: https://josh-yun.github.io/endoumi-download/
- 다운로드 페이지: https://josh-yun.github.io/endoumi-download/download.html
- 설치 파일: [릴리스 목록](https://github.com/josh-yun/endoumi-download/releases)
- 지원 운영체제: Windows 10/11, macOS

이 저장소에는 엔도우미 제품 소스 코드, API 키, 환자 정보 또는 병원 데이터가 포함되지 않습니다.
현재 배포본은 테스트용이며 실제 진료에 적용하기 전에 병원 내부 검증이 필요합니다.

## 회원가입

- 가입 페이지: https://josh-yun.github.io/endoumi-download/signup.html
- 이메일/비밀번호로 Supabase Auth에 가입하고 이메일 확인 없이 계정을 생성하고, 병원 사용 승인 후 앱에서 로그인합니다.
- 신규 가입은 병원 사용 권한이나 AI 키를 자동 배정하지 않습니다. 기존 관리자 승인 절차를 사용합니다.
- 홈페이지에는 공개 publishable key만 사용합니다. 비밀번호·인증 토큰을 로그, localStorage, sessionStorage에 기록하지 않습니다. 확인 링크의 인증 정보는 주소에서 즉시 제거하고 웹 세션은 종료합니다.
- Supabase 설정: 신규 가입 허용, 이메일 확인 끄기, Site URL 및 Redirect URL을 위 가입 페이지로 설정.
- 일반 사용자에게 확인 메일을 발송하려면 Supabase Authentication → Emails → SMTP Settings에 사용자 지정 SMTP를 연결해야 합니다. 기본 발송은 조직 구성원 이메일과 제한된 발송량만 지원합니다.
- 연동 검증: `node --test tests/signup.test.mjs`. 실제 가입 완료는 사용자 직접 가입 후 별도 확인합니다. SMTP 연결은 이메일 확인을 다시 활성화할 때 필요합니다.

## 병원 시스템 접속

- 호평 전용 주소: https://josh-yun.github.io/endoumi-download/connect/?hospital=hopyeong
- 일반 접속: https://josh-yun.github.io/endoumi-download/connect/
- 주소 안내 페이지에는 로그인이 없습니다. 공개 RPC로 최신 내부 주소를 조회한 뒤 기존 `/web/`으로 이동하며, 엔도우미의 기존 비밀번호 인증은 그대로 사용합니다.
- Windows 0.1.23 서버는 기존 병원 계정으로 로그인한 뒤 시작·IP 변경·5분 간격으로 최신 LAN 주소를 자동 등록합니다. 조회가 지연되면 메인 프로그램에서 현재 웹 주소를 복사해 사용합니다.
- 주소 조회에는 인터넷이, 병원 서버 접속에는 같은 내부망 연결이 필요합니다. 브라우저의 내부 서버 연결 실패는 이 페이지가 미리 확인하지 않습니다.
- 연동 계약: [서버 주소 등록 API](docs/hospital-connect.md)
- 검증: `node --test tests/*.test.mjs`, 실제 Supabase 조회·익명 변경 거부 포함 시 `LIVE_DIRECTORY_TEST=1 node --test tests/connect.test.mjs`.

## 역할별 사용 안내

- 다운로드 페이지 `#user-guide`에는 세 역할의 전체 업무를 요약하고, 각 역할의 개요 페이지로 연결합니다. 접수자: `guide/reception.html`, 검사자: `guide/examiner.html`, 검토자: `guide/reviewer.html`.
- 역할 개요에서 전체 할 일·시작 전 확인·인계 기준을 함께 확인하고, 업무를 선택하면 해당 설명과 스크린샷을 별도 HTML 페이지로 엽니다. 각 페이지에 직접 접속·공유할 수 있으며 이전/다음 업무와 브라우저 뒤로 가기를 지원합니다. JavaScript가 없어도 내용과 페이지 이동을 제공합니다.
- 내용 수정: `tools/guide-content.json` → `python3 tools/build_user_guide.py`. 생성된 `site/guide/*.html`을 함께 반영합니다. 설치·연결·문제 해결·Windows 업데이트도 같은 구조에서 제공합니다.
- `site/assets/guide/`의 PNG는 최신 클라이언트의 실제 위젯을 가상 환자 데이터·모의 장치로 실행한 캡처입니다. 접수·검토는 웹 업무 화면, 검사는 설치형 업무 화면입니다. 문진 수정 화면, 수기 입력 전 결과지, 0.1.27의 결과지 복사 버튼·복사 범위 설정과 0.1.29 녹음 상태창 표시 설정 화면을 포함하며 실제 병원·환자 데이터는 사용하지 않았습니다.
- 생성기는 공통 CSS·JavaScript에 파일 내용 해시를 붙여 배포 후 이전 브라우저 캐시가 새 구조에 재사용되지 않도록 합니다. 파일을 수정한 뒤에는 안내 생성기를 다시 실행합니다.
- 안내 스타일은 `site/guide.css`, 스크린샷 확대와 이전 단일 문서 북마크 호환은 `site/guide.js`에서 관리합니다. 확대 창은 Escape로 닫고 원래 링크로 초점을 돌려줍니다. JavaScript를 사용할 수 없으면 이미지 원본을 새 탭에서 엽니다.
- 검증: `node --test tests/*.test.mjs`. 역할별 전체 목록, 직접 링크·이전/다음·뒤로 가기, 모바일 레이아웃, 이미지 확대·키보드 초점도 브라우저로 확인합니다. 시각 기준과 구조 결정은 `DESIGN.md`를 따릅니다.

## Windows 업데이트 안내와 PDF

- 상세 절차: `guide/update.html`의 8개 업무별 페이지. 기존 다운로드 페이지 `#update-guide` 북마크도 새 페이지로 연결합니다. 업무 저장 → 서버 백업 확인 → 덮어 설치 → 검사자 입력 보조 프로그램 승인 → 버전/서버/환자 확인 → 웹 새로고침 → 시험 기록 확인 순서입니다.
- 최신 기능: `guide/update.html#release-notes`, 문진 생략/접수자·검토자 문진 수정/풋스위치 자동 승인 및 직접 검토를 설명합니다. Windows·macOS 0.1.29의 녹음 상태창·서버 기본값·PC별 설정·웹 로그인 1시간 유지를 설명합니다.
- PDF: `site/downloads/Endoumi-Brochure-KO-A4.pdf`, `Endoumi-Brochure-EN-A4.pdf`, `Endoumi-Windows-Update-Guide-KO.pdf`. 생성: `python3 tools/generate_guides.py`. NanumGothic Regular/Bold 글꼴 경로는 `ENDOUMI_GUIDE_FONT_DIR`로 지정할 수 있습니다. Python ReportLab이 필요합니다.
- PDF를 수정한 뒤에는 PNG로 렌더링해 모든 페이지의 글자/잘림/페이지 수를 확인하고 링크를 검증합니다. 소개서 각 1쪽, 업데이트 안내 2쪽입니다.

## 0.1.30 예약 안내

접수자·검토자 안내에 예약 캘린더·검색 목록, 선택 날짜로 등록, 날짜·시간 변경, 환자 정보 수정·삭제를 추가했습니다. 검사자는 오늘 환자만 확인합니다. 신규 예약 캡처는 실제 클라이언트 위젯에 가상 환자만 넣어 생성했습니다. 한국어·영문 소개서와 Windows 업데이트 PDF도 0.1.30 기준으로 갱신합니다.

## 0.2.3 음성 단어장

검사자·검토자 안내의 `guide/examiner-glossary.html`, `guide/reviewer-glossary.html`에서 병원 공통·선생님별 입력과 선택, 체부·전정부의 발음·약어 예시, 권한과 저장·적용 시점, 중복·동시 수정 처리를 안내합니다.

## 0.2.4 녹음 재생·삭제와 누락 확인

검사자의 [녹음 다시듣기·위치 이동·삭제](https://josh-yun.github.io/endoumi-download/guide/examiner-recordings.html) 업무를 추가했습니다. 조각 전체 삭제, 원본·수기 입력 보존, 분석·확정 중 삭제 제한, 삭제 후 재분석과 검사 진행 중 추가 녹음을 설명합니다. 검토자의 원음·누락 경고 확인 및 Windows 업데이트 후 시험 절차도 갱신했습니다. 한국어·영문 소개서 각 1쪽과 Windows 업데이트 PDF 2쪽을 0.2.4 기준으로 다시 생성하고 전 페이지 렌더링을 확인했습니다.

가이드 링크·자산·메뉴·캐시 테스트 22개 통과·1개 조건 제외. 새 업무의 직접 링크·다음 업무·뒤로 가기와 390×844 모바일 화면을 브라우저에서 확인했습니다. 화면의 가로 넘침이 없음을 확인했으며 새 업무는 텍스트 안내입니다.
