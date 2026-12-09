import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'brand'))
from chart_style import COLORS, new_branded_figure, panel_header, add_badge, add_footer, style_axes, save_chart

fig = new_branded_figure(
    eyebrow='2026 HOLIDAY SHOPPING RESULTS',
    title='미국 블프 온라인 매출과 중국 광군제 거래액',
    subtitle='왼쪽: 어도비 집계 미국 온라인 매출(사이버위크 닷새)  ·  오른쪽: 신툰 집계 광군제 36일 거래액 증가율',
)

# 왼쪽: 미국 사이버위크
ax1 = fig.add_axes([0.06, 0.14, 0.40, 0.56])
panel_header(fig, 0.045, 0.475, 0.765, '미국 사이버위크 일별 온라인 매출', '단위: 억 달러')
days = ['추수감사절\n(11/26)', '블랙프라이데이\n(11/27)', '주말\n(11/28~29)', '사이버먼데이\n(11/30)']
vals = [71, 131, 128, 156]
growth = ['+10.4%', '+11.1%', '+8.8%', '+9.5%']
cols = [COLORS['sub'], COLORS['accent'], COLORS['sub'], COLORS['accent']]
bars = ax1.bar(days, vals, color=cols, width=0.58, zorder=3)
style_axes(ax1)
ax1.set_ylim(0, 195)
ax1.tick_params(axis='x', labelsize=14)
ax1.tick_params(axis='y', labelsize=12)
for b, v, g in zip(bars, vals, growth):
    ax1.text(b.get_x() + b.get_width() / 2, v + 4, f'{v}', ha='center', fontsize=19, fontweight='bold', color=COLORS['text'])
    ax1.text(b.get_x() + b.get_width() / 2, v + 17, g, ha='center', fontsize=14, fontweight='bold', color=COLORS['positive'])
add_badge(ax1, 0.5, 182, '닷새 합계 486억 달러, +9.9%', kind='neutral', fontsize=13)

# 오른쪽: 광군제 증가율
ax2 = fig.add_axes([0.62, 0.14, 0.34, 0.56])
panel_header(fig, 0.535, 0.955, 0.765, '광군제(10/7~11/11) 전년대비 증가율', '단위: %')
labels = ['전체 온라인', '종합 이커머스', '즉시배송']
g2 = [4.8, 3.7, 33]
amt = ['1조7,764억 위안', '1조6,790억 위안', '891억 위안']
bars2 = ax2.barh(labels, g2, color=[COLORS['sub'], COLORS['sub'], COLORS['accent']], height=0.55, zorder=3)
style_axes(ax2)
ax2.grid(axis='y', visible=False)
ax2.grid(axis='x', color=COLORS['grid'], linewidth=1, zorder=0)
ax2.invert_yaxis()
ax2.set_xlim(0, 48)
ax2.tick_params(axis='y', labelsize=16)
ax2.tick_params(axis='x', labelsize=12)
for b, v, a in zip(bars2, g2, amt):
    ax2.text(v + 0.8, b.get_y() + b.get_height() / 2, f'+{v}%  ({a})', va='center', fontsize=14, fontweight='bold', color=COLORS['text'])

add_footer(fig, '어도비 애널리틱스 · 신툰(성도환구망) (2026)')
save_chart(fig, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'infographic-bf-singlesday-2026.png'))
