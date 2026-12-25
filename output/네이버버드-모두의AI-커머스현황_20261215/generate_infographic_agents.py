import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'brand'))
from chart_style import COLORS, new_branded_figure, add_footer, save_chart
import matplotlib.patches as patches

# 2026-12-24 기준. 출처: 버드(머니투데이·지디넷코리아 12/16), 모두의 AI(지디넷코리아·AI타임스·헤럴드경제 12/14),
# 제미나이 에이전트(녹색경제신문·디지털데일리 12/15), 닷츠(오픈AI 12/2, 디지털데일리 12/3, Vol.141),
# 뮤즈(메타 뉴스룸·지디넷코리아 12/10, 카카오페이 12/15·뉴스1 12/22), 피클(재경일보 12/4, 일간투데이 12/8, 아이뉴스24 12/4, 이투데이 12/3)
cols = ['서비스', '국내 출시', '쓰는 곳', '주요 연동', '구매와 결제']
rows = [
    ['버드\n네이버', '12월 16일', '별도 앱\n(친구 초대 방식)', '네이버 쇼핑, 예약,\n지도, 캘린더, 메일', '네이버 안에서 장바구니,\n예약까지, 결제는\n이용자 승인'],
    ['모두의 AI\n정부, SKT, 카카오, KT', '12월 15일', '전화, 문자, 카카오톡,\n앱, TV', 'KTX, 공공 증명서,\n공공시설 예약', '이용자 승인 후 처리,\n톡톡박사는 선물하기\n결제까지'],
    ['제미나이 에이전트\n구글', '12월 15일부터\n순차 적용', '제미나이 앱, 웹', '지메일, 캘린더 등\n구글 앱', '한국은 가격 추적과\n비교까지, 구매 대행은\n미국만'],
    ['뮤즈\n메타', '12월 10일', '앱, 웹', '11번가, 무신사,\n올리브영, G마켓 등 9개사', '결제 전 이용자 승인,\n카카오페이 결제\n(12월 22일부터 순차)'],
    ['닷츠\n오픈AI', '12월 3일\n(국내 8개사 연동)', '챗GPT\n(플러스 이상)', '올리브영, 무신사,\nG마켓, 컬리 등 8개사', '대부분 각 쇼핑몰에서\n직접 결제, G마켓과 요기요는\n결제 절차까지'],
    ['피클\n국내 스타트업', '10월 베타', '앱', '공식 제휴 없이\n이용자 계정으로 접속', '네이버, 쿠팡, 무신사 등이\n접속 제한'],
]
HL = 0  # 버드 강조

fig = new_branded_figure(
    eyebrow='AI AGENTS IN KOREA, DECEMBER 2026',
    title='국내 AI 에이전트 6종, 어디까지 맡길 수 있나',
    subtitle='2026년 12월 24일 기준, 공식 발표와 보도 종합',
    figsize=(12, 9.8),
)
for t in fig.texts:
    if t.get_text().startswith('국내 AI 에이전트'):
        t.set_fontsize(24)
    elif t.get_text().startswith('2026년 12월 24일'):
        t.set_fontsize(12.5)

ax = fig.add_axes([0.045, 0.10, 0.91, 0.70])
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')

widths = [0.19, 0.16, 0.16, 0.24, 0.25]
xs = [sum(widths[:i]) for i in range(len(widths))]
head_h = 0.075
row_h = (1 - head_h) / len(rows)

# 헤더
ax.add_patch(patches.Rectangle((0, 1 - head_h), 1, head_h, color='#111111', lw=0))
for x, w, c in zip(xs, widths, cols):
    ax.text(x + 0.012, 1 - head_h / 2, c, ha='left', va='center', fontsize=13.5, fontweight='bold', color='white')

for r, row in enumerate(rows):
    y_top = 1 - head_h - r * row_h
    if r == HL:
        ax.add_patch(patches.Rectangle((0, y_top - row_h), 1, row_h, color=COLORS['line_fill'], lw=0))
    ax.plot([0, 1], [y_top - row_h, y_top - row_h], color=COLORS['divider'], lw=1)
    for c, (x, w, cell) in enumerate(zip(xs, widths, row)):
        if c == 0:
            name, maker = cell.split('\n', 1)
            ax.text(x + 0.012, y_top - row_h * 0.38, name, ha='left', va='center', fontsize=16, fontweight='bold',
                    color=COLORS['accent'] if r == HL else COLORS['text'])
            ax.text(x + 0.012, y_top - row_h * 0.68, maker, ha='left', va='center', fontsize=10.5, color=COLORS['sub'])
        else:
            ax.text(x + 0.012, y_top - row_h / 2, cell, ha='left', va='center', fontsize=11.5,
                    color=COLORS['text'], linespacing=1.45)

add_footer(fig, '각 사 발표, 머니투데이·지디넷코리아·녹색경제신문·재경일보 등 (2026.12)')
save_chart(fig, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'infographic-ai-agents-compare.png'))
