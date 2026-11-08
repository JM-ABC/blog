import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'brand'))
from chart_style import COLORS, new_branded_figure, panel_header, add_badge, add_footer, style_axes, save_chart

fig = new_branded_figure(
    eyebrow='CUSTOMER TREND',
    title='쿠팡 고객, 유출 사고 뒤 1분기에 줄었다가 다시 늘었어요',
    subtitle='개인정보 유출 사고는 2025년 11월에 알려졌어요',
)
ax1 = fig.add_axes([0.06, 0.15, 0.40, 0.58])
panel_header(fig, 0.045, 0.46, 0.765, '프로덕트 커머스 활성 고객 (쿠팡 발표)', '단위: 만 명')
q = ["25년\n3분기", "25년\n4분기", "26년\n1분기", "26년\n2분기", "26년\n3분기"]
c = [2470, 2460, 2390, 2470, 2520]
cols = [COLORS['accent']]*5; cols[2] = COLORS['negative']
b = ax1.bar(q, c, color=cols, width=0.55, zorder=3)
style_axes(ax1); ax1.set_ylim(0, 2900)
for bar, v in zip(b, c):
    ax1.annotate(f'{v:,}', xy=(bar.get_x()+bar.get_width()/2, v), xytext=(0, 6), textcoords='offset points', ha='center', fontsize=13, fontweight='bold', color=COLORS['text'])
add_badge(ax1, 2, 2780, '1분기 70만 명 감소', kind='negative', fontsize=11)

ax2 = fig.add_axes([0.56, 0.15, 0.395, 0.58])
panel_header(fig, 0.54, 0.955, 0.765, '쿠팡 결제추정액 (와이즈앱·리테일)', '단위: 조원, 카드 결제 표본 추정')
m = ["25년\n10월", "25년\n11월", "26년\n2월", "26년\n7월", "26년\n10월"]
v = [5.9005, 5.8929, 5.1113, 6.1253, 6.2033]
cols2 = [COLORS['accent']]*5; cols2[2] = COLORS['negative']
b2 = ax2.bar(m, v, color=cols2, width=0.55, zorder=3)
style_axes(ax2); ax2.set_ylim(0, 7.2)
for bar, val in zip(b2, v):
    ax2.annotate(f'{val:.2f}', xy=(bar.get_x()+bar.get_width()/2, val), xytext=(0, 6), textcoords='offset points', ha='center', fontsize=13, fontweight='bold', color=COLORS['text'])
add_badge(ax2, 4, 6.95, '10월 역대 최대', kind='positive', fontsize=11)

add_footer(fig, '쿠팡 분기 실적 발표 (2025~2026) · 한국경제 (2026)')
save_chart(fig, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'coupang-active-customers-2026q3.png'))
