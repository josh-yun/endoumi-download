#!/usr/bin/env python3
"""Build real, linkable guide pages. Run after editing guide-content.json (stdlib only)."""
import json
import hashlib
import re
import struct
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
OUT = SITE / 'guide'
DATA = json.loads((ROOT / 'tools/guide-content.json').read_text())
OUT.mkdir(exist_ok=True)
ROLES = DATA['roles']


def asset(name):
    # A new URL when bytes change prevents old GitHub Pages/browser cache reuse.
    version = hashlib.sha256((SITE / name).read_bytes()).hexdigest()[:12]
    return f'{name}?v={version}'


def task_url(role, task):
    return f"{role['id']}-{task['id']}.html"


def header(title, description):
    return f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{escape(description, quote=True)}"><meta name="theme-color" content="#fafcfb">
<title>{escape(title)} · 엔도우미 사용 안내</title><link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../{asset('styles.css')}"><link rel="stylesheet" href="../{asset('guide.css')}">
<script src="../{asset('app.js')}" defer></script><script src="../{asset('guide.js')}" defer></script></head>
<body class="manual-page"><a class="manual-skip" href="#main-content">본문으로 바로가기</a>
<header class="manual-header"><a class="brand" href="../index.html"><span class="brand-mark" aria-hidden="true">E</span><span>엔도우미</span></a>
<nav class="manual-header-links" aria-label="사이트 메뉴"><a href="../download.html">다운로드</a><a href="index.html" aria-current="true">사용 안내</a><a href="../connect/">병원 접속</a></nav></header>'''


def footer():
    return '''<footer class="manual-footer"><span>엔도우미 사용 안내</span><a href="support.html">문제가 생겼나요? 도움말 보기 →</a><a href="../download.html#resources">설명 자료 PDF</a></footer>
<dialog class="screen-dialog" aria-label="안내 화면 크게 보기"><form method="dialog"><button autofocus aria-label="확대 화면 닫기">닫기 <span aria-hidden="true">×</span></button></form><img alt=""><p>가상 환자 데이터로 실행한 실제 프로그램 화면입니다. Esc 키로 닫을 수 있습니다.</p></dialog></body></html>'''


def breadcrumb(role=None, title=None):
    result='<ol class="manual-breadcrumb" aria-label="현재 위치"><li><a href="../download.html">다운로드</a></li><li><a href="index.html">사용 안내</a></li>'
    if role:
        result+=f'<li><a href="{role["id"]}.html">{role["name"]}</a></li>' if title else f'<li aria-current="page">{role["name"]}</li>'
    if title:
        result+=f'<li aria-current="page">{escape(title)}</li>'
    return result+'</ol>'


def role_nav(current=None):
    return '<nav class="manual-role-nav" aria-label="담당 역할">'+''.join(f'<a href="{r["id"]}.html"'+(' aria-current="page"' if r['id']==current else '')+f'><strong>{r["name"]}</strong><span>{r["environment"]}</span></a>' for r in ROLES)+'</nav>'


def image(name, caption):
    width, height = struct.unpack('>II', (SITE / 'assets/guide' / f'{name}.png').read_bytes()[16:24])
    return f'''<figure class="manual-screen"><a href="../assets/guide/{name}.png" target="_blank" rel="noopener" data-enlarge aria-label="{escape(caption,quote=True)} — 크게 보기"><img src="../assets/guide/{name}.png" width="{width}" height="{height}" alt="{escape(caption,quote=True)}" decoding="async"></a><figcaption><span>{escape(caption)}</span><a href="../assets/guide/{name}.png" target="_blank" rel="noopener" data-enlarge>화면 크게 보기 ↗<span class="sr-only"> (확대 창 또는 새 탭)</span></a></figcaption></figure>'''


def task_rows(role):
    return '<ol class="manual-tasks">'+''.join(f'''<li><a href="{task_url(role,t)}"><span class="manual-task-number" aria-hidden="true">{i:02}</span><span><strong>{escape(t['title'])}</strong><span>{escape(t['hint'])}</span></span><span class="manual-task-arrow" aria-hidden="true">→</span></a></li>''' for i,t in enumerate(role['tasks'],1))+'</ol>'


def overview(role):
    is_update=role['id']=='update'
    title=f'{role["name"]} 사용 안내' if not is_update else 'Windows 업데이트 안내'
    body=header(title,role['title']).replace('class="manual-page"', 'class="manual-page manual-overview-page"')+'<main id="main-content" class="manual-container">'+breadcrumb(role)
    body+=f'<div class="manual-page-title"><p class="eyebrow dark">{role["environment"]}</p><h1>{title}</h1><p>{role["title"]}</p></div>'
    if not is_update:
        body+=role_nav(role['id'])
    body+=f'''<div class="manual-overview"><section aria-labelledby="task-list-title"><div class="manual-section-heading"><h2 id="task-list-title">{'업데이트 순서' if is_update else '내가 할 일'}</h2><span>{len(role['tasks'])}개 업무</span></div><p class="manual-list-description">{role['lead']}</p>{task_rows(role)}</section>
<aside class="manual-context"><section><p class="manual-context-label">시작 전 확인</p><h2>{'업데이트 전 준비' if is_update else '업무 환경'}</h2><p>{role['before']}</p><a href="start.html">설치·병원 연결 방법 →</a></section><section><p class="manual-context-label">{'완료 기준' if is_update else '업무를 마칠 때'}</p><h2>{'업데이트 후 확인' if is_update else '인계 기준'}</h2><p>{role['handoff']}</p></section><p class="manual-caption">이 페이지는 사용법 안내입니다. 실제 등록·저장·확정은 엔도우미에서 진행합니다.</p></aside></div>'''
    if is_update:
        # Release scope and update FAQ remain available without a second long step list.
        body+='<details id="release-notes" class="manual-release-notes"><summary>Windows·macOS 0.1.29에서 달라진 점</summary>'+DATA['latest']+'</details>'
    body+='</main>'+footer()
    (OUT/f'{role["id"]}.html').write_text(body)


def detail(role, task, index):
    is_update=role['id']=='update'
    body=header(task['title'],task['hint'])+'<main id="main-content" class="manual-container">'+breadcrumb(role,task['title'])
    if not is_update:
        body+=role_nav(role['id'])
    sidebar=f'''<aside class="manual-sidebar"><a class="manual-back" href="{role['id']}.html">← {role['name']} 전체 할 일</a><nav class="manual-task-nav" aria-label="{role['name']} 업무 목록"><ol>'''
    for i,t in enumerate(role['tasks'],1):
        current=' aria-current="page"' if t['id']==task['id'] else ''
        sidebar+=f'<li><a href="{task_url(role,t)}"{current}><span>{i:02}</span><span>{escape(t["title"])}</span></a></li>'
    sidebar+='</ol></nav><a class="manual-sidebar-help" href="support.html">연결·녹음·저장 문제 해결 →</a></aside>'
    body+='<div class="manual-workspace">'+sidebar+f'''<article class="manual-detail"><header class="manual-detail-heading"><p class="eyebrow dark">{role['name']} · {index+1:02} / {len(role['tasks']):02}</p><h1>{escape(task['title'])}</h1><p>{escape(task['hint'])}</p></header><div class="manual-instructions{' manual-instructions-text' if not (task['image'] or task.get('images')) else ''}"><section aria-labelledby="instructions-title"><h2 id="instructions-title">이렇게 진행하세요</h2><ol class="manual-actions">'''
    body+=''.join(f'<li>{a}</li>' for a in task['actions'])+'</ol>'
    if task['note']:
        body+=f'<aside class="manual-note"><strong>함께 확인해 주세요</strong><p>{task["note"]}</p></aside>'
    body+='</section>'
    if task.get('images'):
        body += '<div class="manual-screens" aria-label="기능 화면 예시">'
        body += ''.join(image(screen['name'], screen['caption']) for screen in task['images'])
        body += '</div>'
    elif task['image']:
        captions={'intake-edit':'사전 문진 수정 양식 · 가상 환자 예시','exam-start':'검사 시작 전 · 환자·문진·마이크 확인','exam-record':'검사 시작 후 · 녹음 시작과 검사 종료','review-console':'검사 종료 후 · 직접 입력·검토','review-report':'결과지 · 수기 입력 전 예시','reception-patient':'신규 환자 등록 · 환자 정보','reception-procedure':'신규 환자 등록 · 검사 선택','reception-intake':'신규 환자 등록 · 기본 상태 문진','reception-confirm':'신규 환자 등록 · 등록 확인'}
        body+=image(task['image'],captions.get(task['image'],task['title']))
    body+='</div>'+f'<aside class="manual-done"><strong>마치기 전 확인</strong><p>{task["done"]}</p></aside>'
    body+='<nav class="manual-pagination" aria-label="이전·다음 업무">'
    if index:
        prev=role['tasks'][index-1]
        body+=f'<a href="{task_url(role,prev)}"><span>← 이전 업무</span><strong>{escape(prev["title"])}</strong></a>'
    else:
        body+=f'<a href="{role["id"]}.html"><span>← 업무 목록</span><strong>{role["name"]} 전체 할 일</strong></a>'
    if index<len(role['tasks'])-1:
        nex=role['tasks'][index+1]
        body+=f'<a href="{task_url(role,nex)}"><span>다음 업무 →</span><strong>{escape(nex["title"])}</strong></a>'
    else:
        body+=f'<a href="{role["id"]}.html"><span>업무 목록으로 →</span><strong>{role["name"]} 전체 할 일</strong></a>'
    body+='</nav></article></div></main>'+footer()
    (OUT/task_url(role,task)).write_text(body)


for role in [*ROLES,DATA['update']]:
    overview(role)
    for index, task in enumerate(role['tasks']):
        detail(role,task,index)

# Common guide pages use the same header and clear destinations.
hub=header('역할별 사용 안내','접수자·검사자·검토자가 해야 할 업무와 스크린샷 사용 안내')+'<main id="main-content" class="manual-container">'+breadcrumb()
hub+='''<div class="manual-page-title"><p class="eyebrow dark">엔도우미 사용 안내</p><h1>내 역할의 할 일을 확인하세요.</h1><p>업무 목록에서 필요한 일을 선택하면 스크린샷과 자세한 방법을 볼 수 있습니다.</p></div>'''+role_nav()
hub+='<div class="manual-role-overviews">'
for role in ROLES:
    hub+=f'<section><div class="manual-section-heading"><h2><a href="{role["id"]}.html">{role["name"]} <span aria-hidden="true">→</span></a></h2><span>{role["environment"]}</span></div><ol>'+''.join(f'<li><a href="{task_url(role,t)}">{escape(t["title"])}</a></li>' for t in role['tasks'])+'</ol></section>'
hub+='</div><div class="manual-utility-links"><a href="start.html">처음 설치·병원 연결 →</a><a href="update.html">Windows 업데이트 →</a><a href="support.html">문제 해결 →</a></div></main>'+footer()
(OUT/'index.html').write_text(hub)
start=header('처음 설치·병원 연결','처음 설치하고 병원 메인 PC에 연결하는 방법')+'<main id="main-content" class="manual-container manual-reference">'+breadcrumb(title='설치·병원 연결')+'<div class="manual-page-title"><p class="eyebrow dark">처음 시작하기</p><h1>설치하고 병원 시스템에 연결하세요.</h1><p>메인 PC는 서버를 실행하고 다른 PC는 같은 병원 네트워크에서 연결합니다.</p></div>'+DATA['quickstart']+DATA['connection']+DATA['install_help']+'<a class="manual-reference-cta" href="index.html">연결을 마쳤다면 내 역할의 할 일 보기 →</a></main>'+footer()
# Section templates were authored for the download page. Resolve their relative links here.
start=start.replace('href="connect/"','href="../connect/"')
(OUT/'start.html').write_text(start)
faq=DATA['faq'].replace('<a class="guide-top" href="#user-guide"','<a class="guide-top" href="index.html"')
support=header('문제 해결','연결·마이크·AI·저장·업데이트 문제 해결 안내')+'<main id="main-content" class="manual-container manual-reference">'+breadcrumb(title='문제 해결')+'<div class="manual-page-title"><p class="eyebrow dark">도움이 필요할 때</p><h1>막힌 상황부터 확인하세요.</h1><p>상황을 선택해 확인할 항목을 펼쳐 보세요.</p></div>'+faq+DATA['update_faq'].replace('href="connect/"','href="../connect/"')+'</main>'+footer()
(OUT/'support.html').write_text(support)
print(f'Built {len(list(OUT.glob("*.html")))} guide pages from tools/guide-content.json')

# Shared site navigation must load current styles/scripts after a deployment too.
for filename in ['index.html', 'download.html', 'signup.html', 'connect/index.html']:
    path = SITE / filename
    html = re.sub(
        r'(href|src)="((?:\.\./)?)(styles\.css|guide\.css|app\.js|guide\.js)(?:\?v=[a-f0-9]+)?"',
        lambda match: f'{match[1]}="{match[2]}{asset(match[3])}"',
        path.read_text(),
    )
    path.write_text(html)
