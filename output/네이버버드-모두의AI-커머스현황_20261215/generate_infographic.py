import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'brand'))
from chart_style import COLORS, new_branded_figure, panel_header, add_badge, add_footer, style_axes, save_chart

# 와이즈앱·리테일 2026년 11월 MAU (연합뉴스·스트레이트뉴스 2026.12.02 보도와 대조 완료)
apps = ['쿠팡', '네이버플러스 스토어', '알리익스프레스', '테무', 'G마켓', '11번가']
mau = [3458.8, 1098.8, 936.8, 859.7, 656.2, 651.3]
growth = [0.8, 15.8, 0.7, 2.1, 3.5, 8.4]
NAVER = 1

fig = new_branded_figure(
    eyebrow='NOVEMBER 2026 SHOPPING APP USERS',
    title='네이버플러스 스토어, 11월 이용자 증가율 1위',
    subtitle='종합몰 앱 월간 이용자 수(MAU)와 10월 대비 증가율, 와이즈앱·리테일 표본 추정',
    figsize=(12, 7.5),
)
# 작은 캔버스에 맞춰 헤더 글씨 크기 조정
for t in fig.texts:
    if t.get_text().startswith('네이버플러스 스토어, 11월'):
        t.set_fontsize(24)
    elif t.get_text().startswith('종합몰 앱'):
        t.set_fontsize(12.5)

ax = fig.add_axes([0.25, 0.13, 0.70, 0.62])
panel_header(fig, 0.045, 0.955, 0.77, '월간 이용자 수', '단위: 만 명  |  배지: 10월 대비 증가율')

cols = [COLORS['accent'] if i == NAVER else '#C5CAD3' for i in range(len(apps))]
bars = ax.barh(apps, mau, color=cols, height=0.62, zorder=3)
style_axes(ax)
ax.grid(False)
ax.invert_yaxis()
ax.set_xlim(0, 4700)
ax.set_xticks([])
ax.tick_params(axis='y', length=0, labelsize=15, pad=10)
for i, lab in enumerate(ax.get_yticklabels()):
    lab.set_color(COLORS['text'] if i == NAVER else COLORS['sub'])
    lab.set_fontweight('bold' if i == NAVER else 'normal')

for i, (b, v, g) in enumerate(zip(bars, mau, growth)):
    y = b.get_y() + b.get_height() / 2
    ax.text(v + 50, y, f'{v:,.1f}', va='center', fontsize=15, fontweight='bold',
            color=COLORS['accent'] if i == NAVER else COLORS['text'])
    # 숫자 끝에서 포인트 단위로 띄워 배지를 붙인다 (데이터 좌표로 두면 숫자와 겹침)
    offset = 92 if v >= 1000 else 72
    kind = 'pos' if i == NAVER else 'neutral'
    text = f'+{g}%  증가율 1위' if i == NAVER else f'+{g}%'
    ax.annotate(text, xy=(v, y), xytext=(offset, 0), textcoords='offset points',
                ha='left', va='center', fontsize=14 if i == NAVER else 12.5, fontweight='bold',
                color=COLORS[f'badge_{kind}_text'],
                bbox=dict(boxstyle='round,pad=0.45', facecolor=COLORS[f'badge_{kind}_bg'], edgecolor='none'))

add_footer(fig, '와이즈앱·리테일 (2026.12)')
save_chart(fig, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'infographic-shoppingapp-mau-nov2026.png'))
