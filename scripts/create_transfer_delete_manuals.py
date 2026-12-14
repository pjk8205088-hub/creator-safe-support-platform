from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output' / 'pdf'
OUT.mkdir(parents=True, exist_ok=True)
FONT = r'C:\Windows\Fonts\malgun.ttf'
FONT_BOLD = r'C:\Windows\Fonts\malgunbd.ttf'
pdfmetrics.registerFont(TTFont('Malgun', FONT))
pdfmetrics.registerFont(TTFont('MalgunBold', FONT_BOLD))

NAVY = colors.HexColor('#10233f')
TEAL = colors.HexColor('#007f73')
SKY = colors.HexColor('#eaf5f5')
INK = colors.HexColor('#17202b')
MUTED = colors.HexColor('#657184')
LINE = colors.HexColor('#d8dee8')
RED = colors.HexColor('#b42318')
ORANGE = colors.HexColor('#fff4df')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='KTitle', fontName='MalgunBold', fontSize=24, leading=31, textColor=NAVY, spaceAfter=7))
styles.add(ParagraphStyle(name='KSub', fontName='Malgun', fontSize=11, leading=18, textColor=MUTED, spaceAfter=10))
styles.add(ParagraphStyle(name='KH1', fontName='MalgunBold', fontSize=16, leading=23, textColor=NAVY, spaceBefore=5, spaceAfter=8))
styles.add(ParagraphStyle(name='KH2', fontName='MalgunBold', fontSize=12, leading=18, textColor=TEAL, spaceBefore=4, spaceAfter=5))
styles.add(ParagraphStyle(name='KBody', fontName='Malgun', fontSize=9.5, leading=16, textColor=INK, spaceAfter=6))
styles.add(ParagraphStyle(name='KSmall', fontName='Malgun', fontSize=8.2, leading=13, textColor=MUTED, spaceAfter=4))
styles.add(ParagraphStyle(name='KCenter', fontName='MalgunBold', fontSize=10, leading=15, alignment=TA_CENTER, textColor=NAVY))
styles.add(ParagraphStyle(name='KWhite', fontName='MalgunBold', fontSize=14, leading=19, alignment=TA_CENTER, textColor=colors.white))

def p(text, style='KBody'):
    return Paragraph(text, styles[style])

def header_footer(c, doc, service):
    c.saveState()
    w, h = A4
    c.setFillColor(NAVY); c.rect(0, h-16*mm, w, 16*mm, fill=1, stroke=0)
    c.setFont('MalgunBold', 9); c.setFillColor(colors.white)
    c.drawString(15*mm, h-10*mm, f'EON Korea 운영 매뉴얼 | {service}')
    c.setFont('Malgun', 8); c.setFillColor(MUTED)
    c.drawRightString(w-15*mm, 9*mm, f'{doc.page}')
    c.drawString(15*mm, 9*mm, '비밀번호와 API Secret은 문서에 기록하지 않습니다.')
    c.restoreState()

def mock_screen(title, items, accent=TEAL, width=160*mm, height=65*mm):
    data = [[p(title, 'KWhite')]]
    for label, value in items:
        data.append([p(f'<b>{label}</b><br/><font color="#657184">{value}</font>', 'KBody')])
    t = Table(data, colWidths=[width], rowHeights=[14*mm] + [10*mm]*len(items))
    ts = TableStyle([
        ('BACKGROUND',(0,0),(-1,0),accent), ('BOX',(0,0),(-1,-1),0.8,LINE),
        ('INNERGRID',(0,1),(-1,-1),0.4,LINE), ('BACKGROUND',(0,1),(-1,-1),colors.white),
        ('LEFTPADDING',(0,0),(-1,-1),6*mm), ('RIGHTPADDING',(0,0),(-1,-1),6*mm),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
    ])
    t.setStyle(ts)
    return t

def callout(title, text, color=ORANGE):
    t = Table([[p(f'<b>{title}</b><br/>{text}', 'KBody')]], colWidths=[170*mm])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),color),('BOX',(0,0),(-1,-1),0.7,colors.HexColor('#e0b45c')),('LEFTPADDING',(0,0),(-1,-1),6*mm),('RIGHTPADDING',(0,0),(-1,-1),6*mm),('TOPPADDING',(0,0),(-1,-1),4*mm),('BOTTOMPADDING',(0,0),(-1,-1),4*mm)]))
    return t

def steps(rows):
    data = [[p('순서','KCenter'), p('화면에서 할 일','KCenter'), p('완료 확인','KCenter')]]
    data += [[p(str(i+1),'KCenter'), p(a), p(b)] for i,(a,b) in enumerate(rows)]
    t=Table(data,colWidths=[16*mm,93*mm,61*mm], repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),SKY),('BOX',(0,0),(-1,-1),0.6,LINE),('INNERGRID',(0,0),(-1,-1),0.35,LINE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),3*mm),('RIGHTPADDING',(0,0),(-1,-1),3*mm),('TOPPADDING',(0,0),(-1,-1),3*mm),('BOTTOMPADDING',(0,0),(-1,-1),3*mm)]))
    return t

def build_vercel(path):
    doc=SimpleDocTemplate(str(path), pagesize=A4, rightMargin=15*mm,leftMargin=15*mm,topMargin=23*mm,bottomMargin=15*mm)
    story=[]
    story += [Spacer(1,8*mm), p('Vercel 프로젝트\n이전 및 삭제 매뉴얼','KTitle'), p('현재 소유자 계정에서 다른 Vercel 팀으로 프로젝트를 옮기거나, 삭제 전 안전하게 정리하는 절차입니다.','KSub')]
    story += [mock_screen('Vercel Dashboard', [('프로젝트','creator-safe-support-platform'),('현재 팀','pjk8205088-hub\'s projects'),('대상','dosel7077@gmail.com 계정으로 만든 Vercel 팀')]), Spacer(1,5*mm), callout('먼저 알아두기','Vercel 프로젝트 이전은 이메일 계정 자체가 아니라 <b>Vercel 팀</b>을 대상으로 진행됩니다. 대상 이메일로 팀을 먼저 만든 뒤 이전하세요.')]
    story += [Spacer(1,8*mm), p('1. 프로젝트 이전','KH1'), p('현재 소유자 계정으로 로그인한 상태에서 프로젝트를 대상 팀으로 이전합니다.','KBody')]
    story += [steps([('vercel.com에 현재 소유자 계정으로 로그인합니다.','오른쪽 상단 프로필과 현재 팀이 맞는지 확인합니다.'),('Projects에서 creator-safe-support-platform을 엽니다.','프로젝트 Overview 화면이 표시됩니다.'),('프로젝트 메뉴 아이콘을 누르고 Transfer Project를 선택합니다.','Transfer Project 창이 열립니다.'),('Select a Vercel team에서 대상 팀을 선택합니다.','대상 팀 이름이 선택 상자에 표시됩니다.'),('Next를 누르고 경고 문구와 프로젝트명을 확인합니다.','도메인, 환경변수, 배포 연결 영향을 확인합니다.'),('Transfer를 최종 실행합니다.','프로젝트가 대상 팀 목록에서 보이는지 확인합니다.')]), PageBreak()]
    story += [Spacer(1,6*mm), p('이전 화면 예시','KH1'), mock_screen('Project Menu', [('Transfer Project','프로젝트를 다른 Vercel 팀으로 이전'),('Settings','프로젝트 설정과 환경변수 관리'),('Manage Domains','도메인 연결 상태 확인')], accent=NAVY), Spacer(1,5*mm), mock_screen('Transfer Project', [('From','pjk8205088-hub\'s projects'),('To','Select a Vercel team'),('Next','대상 팀 선택 후 다음 단계로 이동')], accent=TEAL)]
    story += [Spacer(1,6*mm), callout('이전 후 점검','대상 팀에서 Production Deployment 상태, eon8.co.kr 도메인, GitHub 연결, 환경변수를 각각 확인하세요.', SKY)]
    story += [Spacer(1,8*mm), p('2. Vercel 프로젝트 삭제','KH1'), p('삭제는 복구가 제한될 수 있으므로 먼저 배포 기록과 환경변수를 별도로 보관합니다.','KBody')]
    story += [steps([('Project Settings를 엽니다.','삭제 대상 프로젝트명이 맞는지 확인합니다.'),('General 또는 하단 Danger Zone으로 이동합니다.','Delete Project 영역을 찾습니다.'),('프로젝트명을 직접 입력합니다.','오타 방지용 확인 입력이 완료됩니다.'),('Delete Project를 누릅니다.','삭제 확인 대화상자가 나타납니다.'),('최종 확인을 누릅니다.','프로젝트가 목록에서 사라집니다.')]), Spacer(1,5*mm), callout('삭제 전 체크리스트','도메인 DNS, GitHub 저장소, 환경변수, 배포 URL, 데이터베이스 백업을 확인한 후 삭제하세요.', colors.HexColor('#ffe8e6'))]
    story += [PageBreak(), Spacer(1,6*mm), p('3. 문제 해결','KH1'), p('대상 팀이 목록에 보이지 않으면 대상 이메일로 Vercel에 로그인해 팀을 먼저 생성해야 합니다. 현재 계정이 프로젝트 소유자가 아니면 Transfer Project 메뉴가 보이지 않을 수 있습니다.','KBody'), p('삭제 버튼이 보이지 않으면 팀 권한과 프로젝트 소유권을 확인하고, 조직 정책 또는 결제 플랜 제한을 확인하세요.','KBody'), mock_screen('확인 완료 화면', [('Team Overview','대상 팀의 프로젝트 목록에 프로젝트 표시'),('Production','배포 상태 Ready'),('Domains','eon8.co.kr 연결 확인'),('Settings','환경변수와 Git 연결 확인')], accent=TEAL)]
    doc.build(story, onFirstPage=lambda c,d: header_footer(c,d,'Vercel'), onLaterPages=lambda c,d: header_footer(c,d,'Vercel'))

def build_railway(path):
    doc=SimpleDocTemplate(str(path), pagesize=A4, rightMargin=15*mm,leftMargin=15*mm,topMargin=23*mm,bottomMargin=15*mm)
    story=[]
    story += [Spacer(1,8*mm), p('Railway 프로젝트\n이전 및 삭제 매뉴얼','KTitle'), p('Railway 프로젝트를 다른 워크스페이스로 옮기거나, 서비스와 데이터를 확인한 뒤 프로젝트를 삭제하는 절차입니다.','KSub')]
    story += [mock_screen('Railway Workspace', [('프로젝트','influencer-korea'),('환경','production'),('서비스','influencer-korea API'),('주의','환경변수와 데이터베이스는 별도 확인 필요')], accent=colors.HexColor('#5d43d6')), Spacer(1,5*mm), callout('Railway에서 꼭 확인할 것','프로젝트 이전은 서비스 코드만 옮기는 작업이 아닐 수 있습니다. 환경변수, PostgreSQL/Turso 등 데이터 저장소, 도메인, 배포 설정을 별도로 점검하세요.')]
    story += [Spacer(1,8*mm), p('1. Railway 프로젝트 이전','KH1'), p('대상 워크스페이스가 준비되어 있고 현재 계정에 프로젝트 관리 권한이 있어야 합니다.','KBody')]
    story += [steps([('railway.com에 현재 계정으로 로그인합니다.','현재 Workspace와 프로젝트명이 맞는지 확인합니다.'),('프로젝트의 Settings를 엽니다.','Project Settings 화면이 표시됩니다.'),('Members 또는 Team 메뉴에서 대상 워크스페이스/멤버를 확인합니다.','대상 계정 또는 팀이 초대되어 있는지 확인합니다.'),('프로젝트 이전 또는 워크스페이스 이동 메뉴를 선택합니다.','대상 Workspace 선택창이 열립니다.'),('대상 Workspace를 선택하고 확인합니다.','이전 경고와 권한 범위를 읽습니다.'),('이전을 완료한 뒤 대상 Workspace에서 프로젝트를 엽니다.','서비스, 환경, 도메인이 보이는지 확인합니다.')]), PageBreak()]
    story += [Spacer(1,6*mm), p('이전 전 백업 화면 예시','KH1'), mock_screen('Railway Project Settings', [('General','프로젝트 이름과 기본 설정'),('Members','워크스페이스 멤버와 권한'),('Variables','환경변수는 별도 보안 보관'),('Deployments','최근 배포와 롤백 상태')], accent=colors.HexColor('#5d43d6')), Spacer(1,5*mm), mock_screen('Production Environment', [('Service','influencer-korea'),('Domain','Railway public domain 또는 custom domain'),('Deployment','SUCCESS 상태 확인'),('Database','연결 문자열과 마이그레이션 상태 확인')], accent=TEAL)]
    story += [Spacer(1,6*mm), callout('환경변수 보안','DATABASE_URL, OAuth Secret, PG Secret, webhook secret은 PDF나 메신저에 복사하지 말고 Railway Variables에 직접 저장합니다.', colors.HexColor('#ffe8e6'))]
    story += [Spacer(1,8*mm), p('2. Railway 프로젝트 삭제','KH1'), p('삭제하면 프로젝트 내 서비스, 배포 연결, 환경 설정이 함께 영향을 받을 수 있습니다. 데이터베이스와 볼륨은 특히 먼저 백업합니다.','KBody')]
    story += [steps([('프로젝트 Settings를 엽니다.','삭제할 프로젝트명이 맞는지 확인합니다.'),('환경별 서비스와 데이터베이스를 확인합니다.','삭제 대상과 보존 대상 목록을 작성합니다.'),('데이터베이스 백업과 환경변수 보관을 완료합니다.','복구에 필요한 자료를 별도 보관합니다.'),('Danger Zone 또는 Delete Project를 선택합니다.','삭제 경고 화면이 나타납니다.'),('프로젝트명을 입력하고 삭제를 확인합니다.','최종 삭제 버튼을 눌러 완료합니다.'),('프로젝트 목록에서 사라졌는지 확인합니다.','도메인과 외부 서비스의 연결도 점검합니다.')]), PageBreak()]
    story += [Spacer(1,6*mm), p('3. 삭제 후 점검','KH1'), mock_screen('삭제 후 확인 체크', [('GitHub','저장소와 소스는 별도 보존'),('도메인','DNS가 삭제된 Railway 서비스로 향하지 않는지 확인'),('OAuth','콜백 URL을 새 서비스 주소로 변경'),('결제/웹훅','외부 PG 및 알림 웹훅의 URL 확인')], accent=colors.HexColor('#b42318')), Spacer(1,5*mm), callout('복구 안내','삭제 전 Railway의 백업 가능 여부와 데이터 보존 정책을 확인하세요. 삭제 버튼은 테스트 환경에서 먼저 검증하는 것이 안전합니다.', ORANGE)]
    doc.build(story, onFirstPage=lambda c,d: header_footer(c,d,'Railway'), onLaterPages=lambda c,d: header_footer(c,d,'Railway'))

build_vercel(OUT / 'Vercel_프로젝트_이전_삭제_매뉴얼.pdf')
build_railway(OUT / 'Railway_프로젝트_이전_삭제_매뉴얼.pdf')

def build_migration(path):
    doc = SimpleDocTemplate(str(path), pagesize=A4, rightMargin=15*mm, leftMargin=15*mm, topMargin=25*mm, bottomMargin=16*mm)
    story = [p('Vercel·Railway 무중단 이전 및 기존 프로젝트 삭제 매뉴얼','KTitle'),
             p('eon8.co.kr 서비스를 새 Vercel/Railway 프로젝트로 옮긴 뒤 정상 운영을 확인하고 기존 프로젝트를 안전하게 삭제하는 절차입니다.','KSub'),
             mock_screen('Migration Control Center', [('현재 서비스','eon8.co.kr / login?next=/studio'),('새 환경','Vercel 프로젝트 + Railway 프로젝트'),('완료 조건','DNS 전환 후 24~48시간 무중단 확인')], accent=TEAL),
             callout('핵심 원칙','기존 프로젝트는 새 환경에서 로그인·회원가입·결제·관리자 기능이 모두 정상 작동하고, DNS가 새 환경을 가리킨 뒤에만 삭제합니다.', ORANGE),
             p('1. 새 프로젝트 생성','KH1'), p('기존 프로젝트와 별개로 새 Vercel 프로젝트와 새 Railway 프로젝트를 만듭니다. 새 프로젝트의 이름과 소유 팀을 기록합니다.','KBody'),
             steps([('Vercel에서 New Project를 선택합니다.','새 프로젝트명이 목록에 보입니다.'),('Railway에서 New Project를 선택합니다.','새 Workspace와 Project ID를 기록합니다.'),('production 환경과 앱 서비스를 만듭니다.','서비스 도메인과 환경 이름을 확인합니다.'),('PostgreSQL/MySQL 등 필요한 DB를 새 프로젝트에 생성합니다.','DB 연결 정보가 발급됩니다.')]), PageBreak(),
             p('2. 소스 코드와 환경변수 이전','KH1'),
             mock_screen('Environment Transfer Checklist', [('소스','GitHub 저장소와 배포 브랜치 확인'),('환경변수','OAuth·DB·PG·웹훅 값을 새 서비스에 등록'),('보안','Secret 값은 PDF나 메신저에 기록하지 않음'),('검증','빌드와 헬스체크 통과')], accent=colors.HexColor('#2563eb')),
             steps([('새 Vercel 프로젝트에 Git 저장소를 연결합니다.','빌드가 시작됩니다.'),('새 Railway 서비스에도 같은 저장소를 연결합니다.','배포 서비스가 생성됩니다.'),('기존 환경변수 이름만 새 환경에 등록합니다.','값은 원본 Secret Manager에서 직접 복사합니다.'),('빌드·마이그레이션·헬스체크를 실행합니다.','새 서비스가 정상 응답합니다.')]),
             p('3. PostgreSQL/MySQL 백업 및 복원','KH1'),
             steps([('서비스를 잠시 점검 모드로 두고 최종 백업을 생성합니다.','백업 파일과 생성 시각을 기록합니다.'),('PostgreSQL은 pg_dump/pg_restore, MySQL은 mysqldump/mysql 방식으로 복원합니다.','테이블·인덱스·문자셋을 확인합니다.'),('새 DB의 DATABASE_URL 또는 연결 변수를 갱신합니다.','API가 새 DB를 바라봅니다.'),('회원·후원·결제·관리자 이력을 표본 조회합니다.','핵심 데이터가 일치합니다.')]), PageBreak(),
             p('4. OAuth·PG·웹훅·도메인 변경','KH1'),
             mock_screen('External Integration Cutover', [('OAuth','Naver/Kakao/Google callback URL을 새 API 주소로 등록'),('Eximbay/PG','Return URL·Approval URL·Webhook URL 변경'),('웹훅','결제·알림·카카오톡 등 외부 callback 변경'),('DNS','eon8.co.kr을 새 서비스 주소로 연결')], accent=colors.HexColor('#7c3aed')),
             callout('주의','OAuth와 PG 설정은 서비스별 개발자 콘솔에서 새 주소를 등록한 뒤 기존 주소를 바로 삭제하지 말고 전환 기간 동안 함께 유지합니다.', ORANGE),
             p('5. 새 주소에서 통합 테스트','KH1'),
             steps([('홈페이지와 /login?next=/studio에 접속합니다.','HTTPS와 리다이렉트가 정상입니다.'),('팬·인플루언서·관리자 계정으로 로그인합니다.','역할별 페이지로 이동합니다.'),('회원가입과 프로필·갤러리 저장을 테스트합니다.','DB에 새 기록이 생성됩니다.'),('캐시 충전·후원·상품 구매를 테스트합니다.','PG 승인·취소·웹훅·관리자 이력이 갱신됩니다.'),('관리자에서 회원·결제·후원·정산 기록을 확인합니다.','운영 화면의 데이터가 일치합니다.')]), PageBreak(),
             p('6. DNS 전환과 24~48시간 관찰','KH1'),
             mock_screen('Go-Live Monitor', [('도메인','eon8.co.kr DNS가 새 서비스로 향함'),('응답','홈·로그인·API·관리자 헬스체크 정상'),('로그','5xx·OAuth 오류·결제 웹훅 실패 없음'),('관찰','최소 24~48시간 유지')], accent=colors.HexColor('#00875a')),
             steps([('DNS TTL을 낮추고 새 서비스 주소를 등록합니다.','DNS 전파를 기다립니다.'),('여러 네트워크에서 eon8.co.kr을 확인합니다.','이전·새 환경이 섞이지 않는지 확인합니다.'),('로그와 결제 관리자 화면을 주기적으로 확인합니다.','오류와 누락을 기록합니다.'),('24~48시간 정상 운영을 확인합니다.','롤백 필요성이 없음을 확인합니다.')]),
             p('7. 기존 프로젝트 삭제','KH1'),
             callout('삭제 전 최종 승인표','[ ] DB 백업 다운로드 완료  [ ] 환경변수 보관 완료  [ ] OAuth/PG/웹훅 새 주소 확인  [ ] DNS 새 환경 확인  [ ] 24~48시간 정상 운영  [ ] 기존 도메인·볼륨·서비스 삭제 범위 확인', colors.HexColor('#fee4e2')),
             steps([('Vercel에서 creator-safe-support-platform의 Settings를 엽니다.','삭제할 프로젝트가 맞는지 확인합니다.'),('Vercel Danger Zone에서 Delete Project를 선택합니다.','프로젝트명 입력 경고를 확인합니다.'),('Railway에서 기존 fantastic-unity 프로젝트를 엽니다.','influencer-korea·PostgreSQL·MySQL 포함 여부를 확인합니다.'),('Railway Project Settings의 Delete Project를 선택합니다.','삭제 경고와 프로젝트명을 확인합니다.'),('삭제 후 eon8.co.kr과 새 서비스가 계속 응답하는지 확인합니다.','최종 운영 상태를 기록합니다.')]),
             p('롤백 기준','KH1'), p('로그인·결제·DB 조회에 치명적 오류가 발생하면 기존 프로젝트를 즉시 삭제하지 말고 DNS를 이전 서비스로 되돌립니다. 문제를 해결한 뒤 재전환합니다.','KBody'),
             callout('보안 안내','이 문서에는 계정 비밀번호, OAuth Client Secret, DB 비밀번호, PG 키를 넣지 않습니다. Secret은 각 서비스의 환경변수·Secret Manager에만 보관하세요.', ORANGE)]
    doc.build(story, onFirstPage=lambda c,d: header_footer(c,d,'이전/삭제'), onLaterPages=lambda c,d: header_footer(c,d,'이전/삭제'))

build_migration(OUT / 'Vercel_Railway_무중단_이전_삭제_매뉴얼.pdf')
print(OUT / 'Vercel_프로젝트_이전_삭제_매뉴얼.pdf')
print(OUT / 'Railway_프로젝트_이전_삭제_매뉴얼.pdf')
print(OUT / 'Vercel_Railway_무중단_이전_삭제_매뉴얼.pdf')
