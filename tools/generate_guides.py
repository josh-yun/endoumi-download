#!/usr/bin/env python3
"""Generate and publish the dated Endoumi product and Windows update PDFs."""
import os
import shutil
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/pdf'
OUT.mkdir(parents=True, exist_ok=True)
FONT = Path(os.environ.get('ENDOUMI_GUIDE_FONT_DIR', str(Path.home() / 'Library/Fonts')))
for name, file in [('Guide','NanumGothic-Regular.ttf'),('GuideBold','NanumGothic-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT/file)))
pdfmetrics.registerFontFamily('Guide',normal='Guide',bold='GuideBold',italic='Guide',boldItalic='GuideBold')
NAVY=colors.HexColor('#081d39'); BLUE=colors.HexColor('#174b86'); INK=colors.HexColor('#10223b'); MUTED=colors.HexColor('#526177')
styles={
 'title':ParagraphStyle('title',fontName='GuideBold',fontSize=26,leading=35,textColor=NAVY,spaceAfter=15,wordWrap='CJK'),
 'h':ParagraphStyle('h',fontName='GuideBold',fontSize=13,leading=19,textColor=BLUE,spaceBefore=13,spaceAfter=6,wordWrap='CJK'),
 'body':ParagraphStyle('body',fontName='Guide',fontSize=10,leading=15,textColor=INK,spaceAfter=8,wordWrap='CJK'),
 'small':ParagraphStyle('small',fontName='Guide',fontSize=8.7,leading=13,textColor=MUTED,spaceAfter=8,wordWrap='CJK'),
}
URL='https://josh-yun.github.io/endoumi-download/download.html'
def p(text,style='body'): return Paragraph(text,styles[style])
def section(title,text): return KeepTogether([p(title,'h'),p(text)])
def footer(c,doc):
    w,h=A4
    c.setFillColor(BLUE);c.rect(42,h-30,w-84,3,fill=1,stroke=0)
    c.setFont('Guide',8);c.setFillColor(MUTED)
    c.drawString(42,26,'CareNest | Endoumi | 2026.12.10 | Windows 0.1.30')
    c.drawRightString(w-42,26,str(doc.page))
def make(filename,story,title):
    dest=OUT/filename
    SimpleDocTemplate(str(dest),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=48,bottomMargin=48,title=title,author='CareNest').build(story,onFirstPage=footer,onLaterPages=footer)
    shutil.copy2(dest,ROOT/'site/downloads'/filename)
    print(dest)

ko=[p('엔도우미<br/>접수부터 결과지 검토까지','title'),
 p('검사 중 말한 소견을 수정 가능한 초안으로 정리하고, 병원 내부망에서 접수·검사·검토를 연결합니다. AI 결과와 정상 기본 초안은 의료진이 확인한 뒤 확정합니다.'),
 section('역할에 맞게 사용하는 업무 흐름','<b>접수자</b> · 환자와 검사 종류를 등록하고 사전 문진을 작성합니다. 문진은 건너뛴 뒤 나중에 작성할 수도 있습니다.<br/><b>검사자</b> · 설치형 앱에서 검사를 시작하고 마이크·풋스위치로 녹음을 조작합니다. 위·대장은 각각 시작하고 종료합니다.<br/><b>검토자</b> · 녹음과 초안을 대조하고 수정·저장·확정·인쇄합니다. 접수자와 검토자 모두 문진만 따로 수정할 수 있습니다.'),
 section('Windows·macOS 0.1.30 예약 접수','• <b>날짜·시간 지정:</b> 접수 날짜는 오늘이 기본이며 오늘 또는 미래 날짜를 선택합니다. 예약 시간은 선택 입력입니다. 과거 날짜는 지정할 수 없습니다.<br/>• <b>예약 캘린더·리스트:</b> 예약이 있는 날짜 아래 점이 표시됩니다. 날짜를 누르면 시간순 목록이 나오고 시간 미지정 예약은 뒤에 표시됩니다. 리스트는 이름·환자번호로 검색합니다.<br/>• <b>바로 등록·일정 변경:</b> 캘린더의 선택 날짜 또는 리스트에서 예약을 등록합니다. 검사 시작 전 접수의 날짜·시간을 변경할 수 있습니다.<br/>• <b>환자 관리:</b> 예약 관리 메뉴에서 환자 정보를 수정하거나 환자를 삭제합니다. 삭제는 예약 한 건이 아닌 해당 환자의 모든 접수에 적용됩니다.<br/>• <b>검사자 화면:</b> 오늘 환자만 표시됩니다. 미래 예약은 해당 날짜에 확인합니다. 기존 녹음 상태창·공통 설정·웹 로그인 유지 기능도 포함합니다.'),
 section('한 병원 시스템, 필요한 곳에서 접속','메인 PC가 서버와 데이터를 보관합니다. 검사·녹음은 설치형 앱에서, 접수·검토는 같은 병원 네트워크의 웹에서도 사용할 수 있습니다. 웹 접속에는 담당자 이름, 역할, 메인 PC에 표시된 4자리 연결 코드를 사용합니다.'),
 section('업데이트는 서버 PC부터','업무 저장 → 서버 백업 만들기·최근 백업 확인 → Windows 설치 파일로 덮어 설치 → 검사자 풋스위치 승인 → 현재 버전·서버·환자 목록 확인 → 접수·검토 웹 새로고침·재접속 순서입니다. 상세 절차와 화면 안내는 다운로드 페이지에서 확인하세요.'),
 p('이번 설치본은 Windows·macOS 모두 0.1.30입니다. 사전 문진 원본 수정으로 이미 확정된 결과지가 바뀌지는 않습니다. 실제 진료 전 병원 환경에서 입력·저장 동작을 확인해 주세요.','small'),
 p(f'<link href="{URL}" color="#174b86">다운로드 · 역할별 화면 안내 · 상세 업데이트 방법 ↗</link>','small')]
make('Endoumi-Brochure-KO-A4.pdf',ko,'엔도우미 제품 소개 | Windows 0.1.30')

en=[p('Endoumi<br/>One connected clinical workflow','title'),
 p('Turn spoken findings into an editable draft and connect patient registration, examination and review on the hospital LAN. A clinician checks and approves every final report.'),
 section('Built for each role','<b>Reception:</b> register the patient and procedures. Complete the pre-exam questionnaire now or skip it and fill it in later.<br/><b>Examination:</b> use the desktop app to start each procedure and control recording with a microphone and foot switch.<br/><b>Review:</b> check recordings and drafts, edit, save, finalize and print. Receptionists and reviewers can both edit the questionnaire separately.'),
 section('Appointment registration in version 0.1.30','• <b>Date and optional time:</b> registration defaults to today. Choose today or a future date and optionally enter an appointment time. Past dates are blocked.<br/>• <b>Calendar and searchable list:</b> a dot marks dates with appointments. Select a date to see patients in time order; unspecified times come last. Search the list by name or patient number.<br/>• <b>Register and reschedule:</b> register from the selected calendar date or the list. Change the date and time before any procedure begins.<br/>• <b>Patient management:</b> edit patient information or delete a patient from the appointment menu. Deletion applies to all encounters for that patient, rather than one appointment.<br/>• <b>Examination view:</b> examiners see only today’s patients. Future appointments appear on their date. Floating recording status, hospital defaults and browser login retention remain available.'),
 section('Desktop recording, browser reception and review','The main hospital PC hosts the local server and data. Reception and review can use a browser on the same LAN, with an operator name, role and the four-digit connection code shown on the main PC. Recording and pedal input require the desktop app.'),
 section('Update the server PC first','Save work, create and verify a server backup, install the new Windows version over the existing installation, then approve the examiner input helper when the app opens. Check the version, server and patient list, and refresh/reconnect reception and review browsers. The download page provides detailed instructions.'),
 p('Windows and macOS installers are both version 0.1.30. Updating the questionnaire does not rewrite finalized report snapshots. Verify the workflow in the hospital environment before clinical use.','small'),
 p(f'<link href="{URL}" color="#174b86">Downloads, illustrated role guides and update instructions ↗</link>','small')]
make('Endoumi-Brochure-EN-A4.pdf',en,'Endoumi product overview | Windows 0.1.30')

guide=[p('Windows 업데이트 안내','title'),p('Windows 0.1.30 기준 · 2026년 12월 10일<br/>병원 메인·서버 PC부터 업데이트합니다. 별도 설치형 검사 PC도 같은 버전으로 업데이트하고, 브라우저만 쓰는 접수·검토 PC는 설치 없이 새로고침합니다.'),
 section('1. 진행 중인 업무를 저장합니다','녹음을 중지하고 진행 중인 검사를 종료합니다. 결과지와 문진의 미저장 입력을 저장한 뒤 다른 PC의 업무도 잠시 멈춥니다. 서버 업데이트 중에는 접수·검토 웹 연결이 끊길 수 있습니다.'),
 section('2. 서버 PC에서 백업을 만들고 확인합니다','서버가 실행 중일 때 <b>환경 설정 → 서버 데이터 백업 → 백업 만들기</b>를 선택합니다. 완료 안내와 백업 저장 경로를 확인·기록하고 <b>최근 백업 확인</b>을 실행합니다. 백업 확인이 되지 않으면 전산 담당자와 먼저 점검합니다.'),
 section('3. Windows 설치 파일을 다운로드합니다','다운로드 페이지의 Windows용을 선택합니다. 이 안내의 대상은 <b>Endoumi-0.1.30-Windows-x64.exe</b>입니다. 앱의 <b>환경 설정 → 프로그램 업데이트 → 업데이트 확인 → 다운로드</b>에서도 페이지를 열 수 있습니다. 다운로드 후 설치 파일을 실행해야 업데이트됩니다.'),
 section('4. 기존 앱을 닫고 덮어 설치합니다','엔도우미 창을 종료한 뒤 받은 설치 파일을 실행하고 Windows 설치 권한을 승인합니다. <b>기존 설치 위치를 그대로 사용</b>합니다. 기존 앱 제거·데이터 폴더 삭제는 필요하지 않습니다. 설치 프로그램이 기존 앱과 백그라운드 서버를 정리합니다. 파일 사용 중·접근 거부가 나오면 열린 앱과 보안프로그램의 잠금 여부를 전산 담당자에게 확인합니다. 보안프로그램 전체를 끄지 않습니다. 재부팅 안내가 나오면 저장 상태를 확인한 뒤 재부팅합니다.'),
 section('5. 검사자 PC에서 풋스위치 권한을 승인합니다','앱을 평소처럼 <b>일반 권한</b>으로 실행합니다. 설치 승인과 별도로, 검사자 역할이 있는 Windows 앱 화면이 열리면 권한 승인을 자동 요청합니다. <b>Endoumi Foot Switch Connection</b> 입력 보조 프로그램을 확인하고 Windows 권한 창에서 <b>예</b>를 선택합니다. 앱 전체를 항상 관리자로 실행할 필요는 없습니다.<br/>승인 전에는 업무 화면을 사용할 수 없습니다. Windows 권한 창을 취소했다면 앱의 <b>승인하고 연결</b>로 다시 승인합니다. 관리자 계정이나 암호가 필요하면 전산 담당자에게 요청합니다. 연결 유지 중에는 반복 요청하지 않으며 접수·검토 전용 PC에는 이 요청이 뜨지 않습니다.'),
 p('다음 쪽에서 버전·서버 확인, 웹 재접속 및 업데이트 후 확인 절차를 이어 진행하세요.','small'),PageBreak(),
 p('권한 승인과 업무 재개','title'),
 section('6. 버전·서버·기존 환자를 확인합니다','<b>환경 설정 → 프로그램 업데이트</b>에서 현재 버전 <b>0.1.30</b>을 확인합니다. 기존 병원 설정과 환자 목록, 서버 실행 상태를 확인하고 필요하면 서버 시작을 선택합니다. 로그인이 풀렸다면 기존 병원 계정으로 로그인합니다. 새 병원으로 다시 설정하지 않습니다.'),
 section('7. 접수·검토 웹을 새로고침합니다','서버 PC 업데이트가 끝나면 브라우저에서 <b>Ctrl + F5</b>로 새로고침합니다. 담당자 이름, 메인 PC의 <b>4자리 연결 코드</b>, 접수자 또는 검토자 역할로 다시 접속합니다. 이후 마지막 사용 후 1시간 동안 새로고침해도 로그인이 유지됩니다. 1시간 미사용 또는 로그아웃 후에 다시 로그인합니다. 주소가 열리지 않으면 같은 병원 네트워크와 서버 실행 상태를 확인하고, <b>서버 상태 → 메인 PC IP · 웹 접속 → 웹 주소 복사</b>에서 현재 주소를 다시 받아 여세요.'),
 section('8. 시험 기록으로 예약과 입력을 확인합니다','<b>예약 접수:</b> 시험 환자를 미래 날짜·시간으로 등록합니다. 예약 환자의 캘린더 점과 시간순 목록, 리스트 검색·예약 등록을 확인합니다. 예약 관리에서 날짜·시간 변경과 환자 정보 수정을 확인합니다. 검사자는 오늘 접수만 볼 수 있습니다.<br/><b>입력·녹음:</b> 시험 검사에서 풋스위치로 녹음 시작·중지를 반복합니다. iView 등 함께 쓰는 프로그램이 앞에 있을 때도 입력과 작은 녹음 상태창의 표시·시간이 맞는지 확인합니다.<br/><b>웹 접속:</b> 새로고침 후 새 예약 메뉴를 확인합니다. 로그인은 마지막 사용 후 1시간 유지되며 공용 PC에서는 업무 후 로그아웃합니다.'),
 section('연결 코드와 병원 코드를 구분해 주세요','웹 로그인에 쓰는 연결 코드는 메인 PC의 4자리 숫자입니다. 병원 접속 안내 페이지의 병원 코드는 병원 로그인 이메일에서 @ 앞부분입니다. 서버의 병원 계정 로그인은 기존 이메일·비밀번호를 사용합니다. Windows 자동 실행은 <b>환경 설정 → Windows 로그인 시 자동 실행</b>에서 확인합니다.'),
 section('문제가 계속된다면','새 문진 버튼이 없으면 서버·설치형 PC 버전과 웹 새로고침을 확인합니다. 저장 충돌 안내라면 입력 내용을 확인한 뒤 창을 닫고 다시 열어 최신 문진을 확인합니다. <b>환경 설정 → 오류 리포트 보내기</b>로 전송하고 접수번호, 발생 시각, 버전, 함께 실행한 프로그램 이름과 승인 여부를 기록해 전달합니다. 복구·이전 버전 적용은 백업을 확인한 뒤 담당자와 진행하고 데이터 폴더를 임의로 삭제하지 않습니다.'),
 p(f'<link href="{URL}#update-guide" color="#174b86">최신 온라인 업데이트 안내 ↗</link>','small')]
make('Endoumi-Windows-Update-Guide-KO.pdf',guide,'엔도우미 Windows 업데이트 안내 | 0.1.30')
