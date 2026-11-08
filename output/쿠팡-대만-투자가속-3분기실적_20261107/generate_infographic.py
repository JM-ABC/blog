import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'brand'))
from chart_style import COLORS, new_branded_figure, panel_header, add_badge, add_footer, style_axes, save_chart

fig = new_branded_figure(
    eyebrow='QUARTERLY PERFORMANCE REVIEW',
    title='쿠팡 성장사업, 매출은 분기 최대, 손실은 전분기보다 늘었어요',
    subtitle='대만 로켓배송, 쿠팡이츠, 파페치 등을 묶은 성장사업 부문 (쿠팡 분기 실적 발표 기준)',
)
q = ["25년\n3분기", "25년\n4분기", "26년\n1분기", "26년\n2분기", "26년\n3분기"]
rev = [1287, 1427, 1328, 1431, 1588]
loss = [292, 300, 329, 219, 269]

ax1 = fig.add_axes([0.06, 0.15, 0.40, 0.58])
panel_header(fig, 0.045, 0.46, 0.765, '성장사업 매출', '단위: 백만 달러')
b1 = ax1.bar(q, rev, color=COLORS['accent'], width=0.55, zorder=3)
style_axes(ax1); ax1.set_ylim(0, 2000)
for b, v in zip(b1, rev):
    ax1.annotate(f'{v:,}', xy=(b.get_x()+b.get_width()/2, v), xytext=(0, 6), textcoords='offset points',
                 ha='center', fontsize=13, fontweight='bold', color=COLORS['text'])
add_badge(ax1, 4, 1850, '전년 동기 대비 +23%', kind='positive', fontsize=11)

ax2 = fig.add_axes([0.56, 0.15, 0.395, 0.58])
panel_header(fig, 0.54, 0.955, 0.765, '성장사업 조정 EBITDA 손실', '단위: 백만 달러')
b2 = ax2.bar(q, loss, color=COLORS['negative'], width=0.55, zorder=3)
style_axes(ax2); ax2.set_ylim(0, 420)
for b, v in zip(b2, loss):
    ax2.annotate(f'-{v}', xy=(b.get_x()+b.get_width()/2, v), xytext=(0, 6), textcoords='offset points',
                 ha='center', fontsize=13, fontweight='bold', color=COLORS['text'])
add_badge(ax2, 3.5, 385, '전분기 대비 손실 5,000만 달러 증가', kind='negative', fontsize=11)

add_footer(fig, '쿠팡 분기 실적 발표 (2025~2026)')
save_chart(fig, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'coupang-developing-offerings-2026q3.png'))
