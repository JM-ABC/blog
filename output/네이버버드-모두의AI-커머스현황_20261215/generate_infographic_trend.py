import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'brand'))
from chart_style import COLORS, new_branded_figure, panel_header, add_footer, style_axes, save_chart

# 네이버플러스 스토어 월간 이용자 수(MAU), 와이즈앱·리테일 기준만 사용 (모바일인덱스 수치 섞지 않음)
# 월별 보도 대조: 25.10 파이낸셜투데이, 25.12·26.1 산경투데이, 26.2 연합(네이트), 26.3 아시아경제(4/1),
# 26.4 아시아경제·한국경제, 26.5 연합(네이트), 26.6 전자신문, 26.7 (네이트 8/3), 26.8 헤럴드경제,
# 26.9 뉴스토마토, 26.10 서울경제, 26.11 연합뉴스·스트레이트뉴스. 전월대비 증감률로 앞뒤 달 정합성 확인 완료
months = ['25.10', '11', '12', '26.1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']
mau = [573.0, 577.8, 644.0, 709.1, 750.7, 795.0, 838.5, 869.4, 880.9, 837.2, 877.0, 823.9, 948.5, 1098.8]

fig = new_branded_figure(
    eyebrow='NAVER PLUS STORE MONTHLY USERS',
    title='네이버플러스 스토어 이용자, 1년 새 1.9배',
    subtitle='월간 이용자 수(MAU), 와이즈앱·리테일 표본 추정',
    figsize=(12, 7.5),
)
for t in fig.texts:
    if t.get_text().startswith('네이버플러스 스토어 이용자'):
        t.set_fontsize(24)
    elif t.get_text().startswith('월간 이용자 수'):
        t.set_fontsize(12.5)

ax = fig.add_axes([0.07, 0.15, 0.87, 0.58])
panel_header(fig, 0.045, 0.955, 0.77, '월별 이용자 수', '단위: 만 명')

x = list(range(len(months)))
ax.fill_between(x, mau, 0, color=COLORS['line_fill'], zorder=1)
ax.plot(x, mau, color=COLORS['accent'], linewidth=3.5, zorder=3)
ax.scatter(x, mau, s=40, color=COLORS['accent'], zorder=4)

style_axes(ax)
ax.grid(axis='y', color=COLORS['grid'], linewidth=1, zorder=0)
ax.set_ylim(0, 1300)
ax.set_yticks([0, 400, 800, 1200])
ax.set_xlim(-0.5, len(months) - 0.5)
ax.set_xticks(x)
ax.set_xticklabels(months)
ax.tick_params(axis='x', labelsize=13, length=0, pad=8)
ax.tick_params(axis='y', labelsize=12, length=0)

# 연도 구분 표시
ax.text(1, -0.135, '2025년', transform=ax.get_xaxis_transform(), ha='center', fontsize=12, color=COLORS['sub'])
ax.text(8, -0.135, '2026년', transform=ax.get_xaxis_transform(), ha='center', fontsize=12, color=COLORS['sub'])

# 주요 지점 값 표시: 1년 전, 여름 고점, 9월 저점, 최신
labels = {1: '577.8', 8: '880.9', 11: '823.9', 13: '1,098.8'}
for i, txt in labels.items():
    dy = -26 if i == 11 else 14
    va = 'top' if i == 11 else 'bottom'
    is_last = i == 13
    ax.annotate(txt, xy=(i, mau[i]), xytext=(0, dy), textcoords='offset points',
                ha='center', va=va, fontsize=17 if is_last else 14, fontweight='bold',
                color=COLORS['accent'] if is_last else COLORS['text'])

ax.scatter([13], [mau[13]], s=140, color=COLORS['accent'], zorder=5, edgecolor='white', linewidth=2)

# 1년 전 대비 배수 배지 (1,098.8 / 577.8 = 1.90)
ax.annotate('2025년 11월 대비 1.9배', xy=(9.2, 1180), ha='center', va='center',
            fontsize=13.5, fontweight='bold', color=COLORS['badge_pos_text'],
            bbox=dict(boxstyle='round,pad=0.5', facecolor=COLORS['badge_pos_bg'], edgecolor='none'))

add_footer(fig, '와이즈앱·리테일 월별 발표 (2025.11~2026.12 보도)')
save_chart(fig, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'infographic-naverplus-mau-trend.png'))
