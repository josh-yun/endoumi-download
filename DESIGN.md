# Design System — 엔도우미 다운로드·사용 안내

## Product Context
- **What this is:** 엔도우미 설치 파일과 역할별 업무 사용법을 제공하는 공개 웹사이트. 환자를 등록하거나 실제 진료 기록을 수정하는 프로그램과는 구분한다.
- **Who it's for:** 접수자, 검사자, 검토자, 병원 메인 PC 담당자.
- **Space/industry:** 병원 내시경 업무 소프트웨어의 사용자 교육·지원.
- **Project type:** 다운로드 사이트 + 업무별 정적 도움말.

## Aesthetic Direction
- **Direction:** 기능 중심의 차분한 업무 안내.
- **Decoration level:** minimal. 구분선·글자·바탕색으로 문맥을 구분한다.
- **Mood:** 제품의 회녹색 계열을 이어 가며, 지금 볼 정보와 다음 행동을 명확하게 보여 준다.
- **Reference sites:** [GOV.UK Navigate a service](https://design-system.service.gov.uk/patterns/navigate-a-service/), [Task list](https://design-system.service.gov.uk/components/task-list/), [Step by step navigation](https://design-system.service.gov.uk/patterns/step-by-step-navigation/).
- 참고 패턴을 그대로 이식하지 않는다. 이 사이트는 실제 업무를 실행하는 서비스가 아니라 안내이므로 작업 완료 상태나 진척률을 표시하지 않는다.

## Typography
- **Display/Hero:** Pretendard 650–700. 기존 한국어 제품 정체성을 유지한다.
- **Body / UI/Labels:** Pretendard 400–650. 역할별 목록은 17–18px, 상세 본문은 15–17px.
- **Data/Tables:** Pretendard + tabular-nums. 업무 번호·버전의 정렬을 유지한다.
- **Code:** 필요한 주소·경로에만 시스템 monospace.
- **Loading:** 기존 assets/fonts/PretendardVariable.woff2를 자체 제공. 외부 글꼴 다운로드에 의존하지 않는다.
- **Scale:** 보조 12–14px, 본문 15–17px, 목록 제목 18px, 영역 제목 22px, 페이지 제목 28–36px.

## Color
- **Approach:** restrained. 단일 회녹색 강조 + 중립적인 바탕.
- **Primary:** #226B62. 현재 역할·현재 업무·다음 이동.
- **Secondary:** #173E42. 브랜드와 제목.
- **Neutrals:** #FAFCFB 배경, #FFFFFF 화면, #EDF5F1 보조 구획, #D6E1DF 선, #53696D 보조 글자, #172E32 본문.
- **Semantic:** success #226B62, warning #875014, error #AD3028, info #173E42. 안내 페이지에서 실제 저장 성공 상태를 만들지 않는다.
- **Dark mode:** 기본은 밝은 화면. 비교 시안의 다크 토글은 실제 제품 지원을 의미하지 않는다.

## Spacing
- **Base unit:** 4px.
- **Density:** 업무 목록은 편안하지만 한눈에 스캔할 수 있는 밀도. 역할별 4–5개 업무를 일반 PC 화면에 함께 표시한다.
- **Scale:** 4, 8, 12, 16, 24, 32, 48, 64px.
- 클릭 대상은 주요 이동에서 44px 이상. 숫자는 장식이 아닌 권장 순서를 나타낸다.

## Layout
- **Approach:** grid-disciplined.
- **전체 상단 메뉴:** 다운로드·사용 안내·병원 접속 3개로 통일한다. 모바일에서도 항목을 빼지 않는다. 회원가입은 본문의 병원 계정 안내에서 연결한다.
- **다운로드:** 설치 파일 + 세 역할의 업무 요약 + 설치·업데이트·도움말·PDF 진입점. 상세 절차를 이어 붙이지 않는다.
- **역할별 개요:** 역할 전환 → 전체 업무 목록 → 시작 전 확인·인계 기준. 목록의 각 행이 상세 페이지로 연결된다.
- **업무 상세:** 데스크톱에서는 왼쪽에 전체 업무 메뉴를 유지하고, 본문에는 한 업무의 행동·스크린샷·마치기 전 확인·이전/다음을 배치한다.
- **페이지 전환:** 실제 HTML 링크를 사용한다. 각 업무를 직접 공유·새로고침할 수 있고 브라우저 뒤로/앞으로 가기를 지원한다. JavaScript가 없어도 안내 내용을 읽고 이동할 수 있다.
- **Grid:** 넓은 화면은 232px 업무 메뉴 + 본문. 본문 내 설명·스크린샷 2열. 1100px 이하에서는 설명·이미지를 순서대로, 760px 이하에서는 전체를 1열로 표시한다.
- **Max content width:** 1320px 안쪽 콘텐츠. 다운로드는 기존 1200px 기준 유지.
- **Border radius:** 4px. 그림자와 그라데이션을 기본 장식으로 사용하지 않는다.
- **스크린샷:** 가상 데이터로 실제 위젯을 실행한 캡처. 확대는 native dialog, Escape 종료·초점 복귀. JavaScript가 없으면 원본을 새 탭에서 연다.

## Motion
- **Approach:** minimal-functional. 상태를 바꾸는 동작에만 짧은 피드백.
- **Easing:** ease-out / ease-in-out.
- **Duration:** hover 150ms. 스크롤 애니메이션과 슬라이드 전환은 사용하지 않는다. reduced-motion에서는 전환을 제거한다.

## Decisions Log
| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-12-04 | 긴 문서를 역할별 개요 + 업무별 HTML 페이지로 분리 | 사용자가 요청한 페이지 전환과 한눈에 보는 역할별 할 일을 충족한다. |
| 2026-12-04 | 글꼴·색상은 기존 제품 시스템을 유지 | 구조 개선에 집중하고 기존 병원 사용자의 친숙함을 유지한다. |
| 2026-12-04 | 스크린샷을 개요에서 상세로 이동 | 목록에서는 전체 할 일을 스캔하고 상세에서는 해당 화면에 집중한다. |
| 2026-12-04 | 완료 체크·읽음 표시를 넣지 않음 | 안내를 읽은 것과 환자 등록·검사·확정을 혼동하지 않게 한다. |
| 2026-12-04 | 최신 문진 수정·문진 생략을 역할 목록에 반영 | Windows 0.1.23의 사용자 행동을 코드·화면과 맞춘다. |
