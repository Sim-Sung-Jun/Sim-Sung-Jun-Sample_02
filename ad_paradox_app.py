import html
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="핵심상품 성장일지",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── 색상 팔레트 ────────────────────────────────────────────
C = {
    "purple_dark":  "#3C3489",
    "purple_mid":   "#534AB7",
    "purple_light": "#AFA9EC",
    "purple_bg":    "#EEEDFE",
    "purple_200":   "#CECBF6",
    "teal_dark":    "#085041",
    "teal_mid":     "#1D9E75",
    "teal_light":   "#9FE1CB",
    "teal_bg":      "#E1F5EE",
    "coral_dark":   "#712B13",
    "coral_mid":    "#D85A30",
    "coral_bg":     "#FAECE7",
    "amber_mid":    "#BA7517",
    "amber_bg":     "#FAEEDA",
    "amber_dark":   "#633806",
    "gray_mid":     "#888780",
    "gray_bg":      "#F1EFE8",
    "red_mid":      "#E24B4A",
    "red_dark":     "#791F1F",
    "red_bg":       "#FCEBEB",
    "red_200":      "#F7C1C1",
    "red_600":      "#A32D2D",
}

# ── 데이터 ────────────────────────────────────────────────
data = {
    "5kg": pd.DataFrame({
        "주차":         ["1주차", "2주차", "3주차", "4주차"],
        "순위":         [59, 21, 17, 4],
        "광고비":       [589225, 1158705, 177736, 514452],
        "클릭수":       [507, 814, 274, 577],
        "주문수":       [49, 137, 34, 79],
        "cvr":          [9.66, 16.83, 12.41, 13.69],
        "판매량":       [62, 108, 91, 153],
        "총매출":       [1435800, 2797200, 2662900, 5339700],
        "광고매출":     [1070100, 3128100, 881600, 2407000],
        "자연매출":     [365700, -330900, 1781300, 2932700],
        "자연매출비율": [25.47, -11.83, 66.89, 54.92],
        "마진":         [5037, 5037, 5037, 5037],
        "순이익":       [-335854, -730580, 262857, 204764],
    }),
    "3kg": pd.DataFrame({
        "주차":         ["1주차", "2주차", "3주차", "4주차"],
        "순위":         [59, 21, 17, 4],
        "광고비":       [111783, 496659, 179468, 630257],
        "클릭수":       [136, 519, 249, 814],
        "주문수":       [13, 51, 38, 95],
        "cvr":          [9.56, 9.83, 15.26, 11.67],
        "판매량":       [31, 125, 169, 354],
        "총매출":       [458900, 2237500, 3590100, 8106600],
        "광고매출":     [255500, 945800, 857200, 2356980],
        "자연매출":     [203400, 1291700, 2732900, 5749620],
        "자연매출비율": [44.32, 57.73, 76.12, 70.93],
        "마진":         [3005, 3005, 3005, 3005],
        "순이익":       [-29806, -170700, 310430, 370487],
    }),
}

# ── 사이드바 ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 핵심상품 성장일지")
    st.markdown(
        "<small style='color:#888'>여수 총각김치 · 광고비 역설 분석</small>",
        unsafe_allow_html=True,
    )
    st.divider()
    product = st.radio("상품 선택", ["5kg", "3kg"])
    st.divider()
    st.caption("데이터 기간: 2026.03.30 — 2026.04.26")

df = data[product]
w2 = df.iloc[1]
w3 = df.iloc[2]
profit_diff = w3["순이익"] - w2["순이익"]
ad_change_pct = (w3["광고비"] - w2["광고비"]) / w2["광고비"] * 100
click_change_pct = (w3["클릭수"] - w2["클릭수"]) / w2["클릭수"] * 100
sales_change_pct = (w3["판매량"] - w2["판매량"]) / w2["판매량"] * 100


def _kpi_card(label, value, badge_text, *, variant):
    """상단 4개 핵심 숫자 — 카드형으로 구분."""
    if variant == "warn":
        bg, bd, accent, b_bg, b_fg = (
            C["red_bg"],
            C["red_200"],
            C["red_mid"],
            "rgba(226, 75, 74, 0.2)",
            C["red_600"],
        )
    else:
        bg, bd, accent, b_bg, b_fg = (
            C["teal_bg"],
            C["teal_light"],
            C["teal_mid"],
            "rgba(29, 158, 117, 0.22)",
            C["teal_dark"],
        )
    return f"""
<div style="background:{bg};border:1px solid {bd};border-left:4px solid {accent};
     border-radius:12px;padding:18px 16px;box-shadow:0 2px 14px rgba(15,23,42,0.08);
     min-height:128px;">
    <div style="font-size:12px;font-weight:600;color:#64748b;margin-bottom:8px;">{label}</div>
    <div style="font-size:24px;font-weight:800;color:#0f172a;line-height:1.2;letter-spacing:-0.02em;">{value}</div>
    <div style="margin-top:14px;">
        <span style="display:inline-block;background:{b_bg};color:{b_fg};
              font-size:11px;font-weight:700;padding:6px 12px;border-radius:999px;">{badge_text}</span>
    </div>
</div>
"""


# ── 두괄식 배너 (상단 KPI 카드와 같은 민트·틸 톤) ───────────
st.markdown(f"""
<div style="background:{C['teal_bg']};border:1px solid {C['teal_light']};border-left:4px solid {C['teal_mid']};
     border-radius:12px;padding:20px 24px;margin-bottom:16px;box-shadow:0 2px 14px rgba(15,23,42,0.06);">
    <span style="display:inline-block;background:{C['teal_light']};color:{C['teal_dark']};
          font-size:11px;font-weight:700;padding:5px 12px;border-radius:999px;">결론 먼저 — 광고비 역설</span>
    <h2 style="color:#0f172a;margin:12px 0 10px;font-size:20px;line-height:1.45;font-weight:800;">
        광고비를 85% 줄였더니 오히려
        <span style="color:{C['teal_mid']};">{profit_diff:,}원 더 벌었다</span>
    </h2>
    <div style="color:#334155;font-size:15px;line-height:1.7;margin:0;">
        <p style="margin:0 0 10px 0;">상식적으로 말이 안 되는 일이 실제로 일어났습니다.</p>
        <p style="margin:0 0 10px 0;">
            2주차에 광고비 <b style="color:{C['teal_dark']};">{w2['광고비']:,}원</b>을 썼는데
            <b style="color:{C['teal_dark']};">-{abs(w2['순이익']):,}원 손실</b>,
            3주차에 <b style="color:{C['teal_dark']};">{w3['광고비']:,}원</b>으로 줄였더니
            <b style="color:{C['teal_dark']};">+{w3['순이익']:,}원 흑자</b>.
        </p>
        <p style="margin:0;">
            이유는 세 가지입니다 —
            <b style="color:{C['teal_dark']};">2주차 과투자, 3주차 자연매출 폭발, 판매량은 생각보다 안 줄었다</b>
        </p>
    </div>
</div>
""", unsafe_allow_html=True)

# ── 핵심 지표 카드 ────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4, gap="medium")
with c1:
    st.markdown(
        _kpi_card(
            "2주차 광고비",
            f"{w2['광고비']:,}원",
            "역대 최고 지출",
            variant="warn",
        ),
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        _kpi_card(
            "2주차 순이익",
            f"{w2['순이익']:,}원",
            "역대 최대 손실",
            variant="warn",
        ),
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        _kpi_card(
            "3주차 광고비",
            f"{w3['광고비']:,}원",
            f"▼ {abs(ad_change_pct):.0f}% 삭감",
            variant="ok",
        ),
        unsafe_allow_html=True,
    )
with c4:
    st.markdown(
        _kpi_card(
            "3주차 순이익",
            f"+{w3['순이익']:,}원",
            f"차이 +{profit_diff:,}원",
            variant="ok",
        ),
        unsafe_allow_html=True,
    )

st.divider()

# ── 2주차 vs 3주차 상세 비교 ──────────────────────────────
st.markdown(
    """
    <div style="font-size:20px;font-weight:700;color:#0f172a;margin-bottom:8px;letter-spacing:-0.02em;">
        2주차 vs 3주차 핵심 수치 비교
    </div>
    <div style="font-size:15px;color:#475569;line-height:1.55;margin-bottom:4px;">
        광고비가 줄었는데 순이익이 역전된 결정적 차이 — 자연매출이 핵심입니다
    </div>
    """,
    unsafe_allow_html=True,
)

left, mid, right = st.columns([5, 1, 5])

with left:
    st.markdown(f"""
    <div style="background:{C['red_bg']};border-radius:12px;padding:18px 20px;">
        <div style="font-size:15px;font-weight:600;color:{C['red_600']};margin-bottom:12px;">2주차 — 손실</div>
        <div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;gap:12px;">
            <span style="color:#64748b;">광고비</span>
            <span style="color:{C['red_mid']};font-weight:600;">{w2['광고비']:,}원</span>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;gap:12px;">
            <span style="color:#64748b;">광고매출</span>
            <span style="color:{C['red_mid']};font-weight:600;">{w2['광고매출']:,}원</span>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;gap:12px;">
            <span style="color:#64748b;">자연매출</span>
            <span style="color:{C['red_mid']};font-weight:600;">{w2['자연매출']:,}원</span>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;gap:12px;">
            <span style="color:#64748b;">판매량</span>
            <span style="color:#334155;font-weight:500;">{int(w2['판매량'])}개</span>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;gap:12px;">
            <span style="color:#64748b;">마진 합계</span>
            <span style="color:#334155;font-weight:500;">{int(w2['마진'] * w2['판매량']):,}원</span>
        </div>
        <div style="border-top:1px solid {C['red_200']};margin-top:10px;padding-top:12px;
              display:flex;justify-content:space-between;font-size:16px;gap:12px;">
            <span style="color:{C['red_600']};font-weight:700;">순이익</span>
            <span style="color:{C['red_mid']};font-weight:700;">{w2['순이익']:,}원</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

with mid:
    st.markdown(
        f"<div style='text-align:center;font-size:30px;color:{C['purple_mid']};padding-top:56px;line-height:1;'>→</div>",
        unsafe_allow_html=True,
    )

with right:
    st.markdown(f"""
    <div style="background:{C['teal_bg']};border-radius:12px;padding:18px 20px;">
        <div style="font-size:15px;font-weight:600;color:{C['teal_dark']};margin-bottom:12px;">3주차 — 흑자</div>
        <div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;gap:12px;">
            <span style="color:#64748b;">광고비</span>
            <span style="color:{C['teal_mid']};font-weight:600;">{w3['광고비']:,}원</span>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;gap:12px;">
            <span style="color:#64748b;">광고매출</span>
            <span style="color:#334155;font-weight:500;">{w3['광고매출']:,}원</span>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;gap:12px;">
            <span style="color:#64748b;">자연매출</span>
            <span style="color:{C['teal_mid']};font-weight:600;">+{w3['자연매출']:,}원</span>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;gap:12px;">
            <span style="color:#64748b;">판매량</span>
            <span style="color:#334155;font-weight:500;">{int(w3['판매량'])}개</span>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;gap:12px;">
            <span style="color:#64748b;">마진 합계</span>
            <span style="color:#334155;font-weight:500;">{int(w3['마진'] * w3['판매량']):,}원</span>
        </div>
        <div style="border-top:1px solid {C['teal_light']};margin-top:10px;padding-top:12px;
              display:flex;justify-content:space-between;font-size:16px;gap:12px;">
            <span style="color:{C['teal_dark']};font-weight:700;">순이익</span>
            <span style="color:{C['teal_mid']};font-weight:700;">+{w3['순이익']:,}원</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown(f"""
<div style="background:{C['purple_bg']};border-radius:12px;padding:16px 20px;
      text-align:center;margin-top:12px;border:1px solid {C['purple_200']};">
    <div style="font-size:15px;color:{C['purple_mid']};font-weight:600;margin-bottom:6px;">순이익 차이</div>
    <div style="font-size:32px;font-weight:700;color:{C['purple_dark']};letter-spacing:-0.02em;">+{profit_diff:,}원</div>
    <div style="font-size:14px;color:#5b5678;margin-top:8px;line-height:1.45;">광고비를 줄였는데 약 100만원 더 벌었다</div>
</div>
""", unsafe_allow_html=True)

st.divider()

# ── 차트 2개 (배경·여백·캡션 높이 통일) ─────────────────────
_CHART_PAPER = "#e8edf5"
_CHART_PLOT = "#f8fafc"
_CHART_MARGIN = dict(t=36, b=56, l=56, r=56)
_CHART_H = 400
_CAPTION_BOX = (
    "<div style='min-height:4.6em;font-size:0.88rem;color:#6b7280;line-height:1.55;margin:0 0 6px 0;'>{}</div>"
)
_FOOTER_BOX = (
    "<div style='margin-top:10px;min-height:52px;display:flex;align-items:center;justify-content:center;"
    "padding:12px 16px;border:1px solid {bd};border-radius:8px;background:{bg};font-size:15px;"
    "font-weight:600;color:{fg};letter-spacing:-0.02em;'>{txt}</div>"
)

col_l, col_r = st.columns(2)

with col_l:
    st.markdown("#### 광고비 vs 순이익 — 역전 드라마")
    st.markdown(
        _CAPTION_BOX.format(html.escape("핵심: 광고비를 크게 줄인 3주차에, 2주차 손실이 바로 흑자로 뒤집혔습니다.")),
        unsafe_allow_html=True,
    )

    bar_colors = [C["gray_mid"], C["red_mid"], C["teal_mid"], C["purple_mid"]]

    fig1 = make_subplots(specs=[[{"secondary_y": True}]])
    fig1.add_trace(
        go.Bar(
            x=df["주차"],
            y=df["광고비"],
            name="광고비 (지출)",
            marker_color=bar_colors,
            marker_line=dict(color="#fff", width=1),
            text=df["광고비"].apply(lambda v: f"{v:,}"),
            textposition="inside",
            insidetextanchor="middle",
            textfont=dict(size=10, color="#1e293b"),
            hovertemplate="%{x}<br><b>광고비</b> %{y:,}원<extra></extra>",
        ),
        secondary_y=False,
    )
    fig1.add_trace(
        go.Scatter(
            x=df["주차"],
            y=df["순이익"],
            name="순이익 (손익)",
            mode="lines+markers",
            line=dict(color="#1e293b", width=3),
            marker=dict(size=12, color=bar_colors, line=dict(color="#fff", width=2)),
            hovertemplate="%{x}<br><b>순이익</b> %{y:,}원<extra></extra>",
        ),
        secondary_y=True,
    )
    fig1.add_hline(y=0, line_dash="dot", line_color="#64748b", line_width=1.5, secondary_y=True)
    fig1.update_layout(
        height=_CHART_H,
        paper_bgcolor=_CHART_PAPER,
        plot_bgcolor=_CHART_PLOT,
        margin=_CHART_MARGIN,
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="top",
            y=0.99,
            x=0.5,
            xanchor="center",
            bgcolor="rgba(248,250,252,0.92)",
            bordercolor="#e2e8f0",
            borderwidth=1,
            font=dict(size=11),
        ),
        font=dict(size=13, color="#1e293b"),
    )
    fig1.update_yaxes(
        title_text="광고비 (원)",
        tickformat=",",
        gridcolor="#e2e8f0",
        secondary_y=False,
        showgrid=True,
    )
    fig1.update_yaxes(
        title_text="순이익 (원)",
        tickformat=",",
        gridcolor="rgba(226,232,240,0.5)",
        zeroline=True,
        zerolinecolor="#94a3b8",
        secondary_y=True,
    )
    fig1.update_xaxes(title_text="주차", tickfont=dict(size=13))
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown(
        _FOOTER_BOX.format(
            bd=C["teal_light"],
            bg=C["teal_bg"],
            fg=C["teal_dark"],
            txt="광고비 ↓ → 순이익 ↑ (역전의 직접 계기)",
        ),
        unsafe_allow_html=True,
    )

with col_r:
    st.markdown("#### 자연매출 변화 — 역전의 핵심")
    st.markdown(
        _CAPTION_BOX.format(
            html.escape("광고를 줄이자 오히려 자연매출이 폭발했습니다 (광고비 0원인 순수 이익)")
        ),
        unsafe_allow_html=True,
    )

    nat_colors = [
        C["gray_mid"],
        C["red_mid"],
        C["teal_mid"],
        C["purple_mid"],
    ]
    fig2 = go.Figure()
    fig2.add_trace(go.Bar(
        x=df["주차"],
        y=df["자연매출"],
        marker_color=nat_colors,
        marker_line_color="#fff",
        marker_line_width=0.5,
        text=df["자연매출"].apply(
            lambda v: f"+{v:,}원" if v > 0 else f"{v:,}원"
        ),
        textposition="outside",
        textfont=dict(size=11, color="#334155"),
        cliponaxis=False,
        hovertemplate="%{x}<br><b>자연매출</b> %{y:,}원<extra></extra>",
    ))
    fig2.add_hline(y=0, line_dash="dot", line_color="#64748b", line_width=1.5)
    fig2.update_layout(
        height=_CHART_H,
        plot_bgcolor=_CHART_PLOT,
        paper_bgcolor=_CHART_PAPER,
        margin=_CHART_MARGIN,
        yaxis=dict(
            title="자연매출 (원)",
            gridcolor="#e2e8f0",
            tickformat=",",
            zeroline=True,
            zerolinecolor="#94a3b8",
        ),
        xaxis=dict(title="주차", tickfont=dict(size=13)),
        showlegend=False,
        font=dict(size=13, color="#1e293b"),
        hovermode="x unified",
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown(
        _FOOTER_BOX.format(
            bd=C["teal_light"],
            bg=C["teal_bg"],
            fg=C["teal_dark"],
            txt="광고비 ↓ → 자연매출 ↑ (역전의 열쇠)",
        ),
        unsafe_allow_html=True,
    )

st.divider()

# ── 이유 3가지 ────────────────────────────────────────────
st.markdown("#### 이유 3가지 — 왜 광고비를 줄였는데 더 벌었나")
st.caption("각각 독립적인 이유가 아니라 연결된 흐름입니다")

r1, r2, r3 = st.columns(3)

with r1:
    st.markdown(f"""
    <div style="background:{C['red_bg']};border-radius:10px;padding:14px 16px;min-height:240px;">
        <span style="background:{C['red_mid']};color:#fff;font-size:10px;
              padding:2px 9px;border-radius:8px;">이유 1 — 과투자</span>
        <p style="color:{C['red_dark']};font-weight:500;margin:8px 0 6px;font-size:12px;">
            광고비가 마진을 초과했다</p>
        <p style="color:{C['red_600']};font-size:11px;line-height:1.7;">
            2주차 광고비 116만원을 썼는데 108개 팔아 번 마진 합계는 54만원이었습니다.
            광고비가 마진의 2배였으니 팔면 팔수록 손해인 구조였습니다.
            광고매출(3,128,100원)이 총매출(2,797,200원)을 초과하는 이상현상까지 발생했습니다.
        </p>
        <div style="background:{C['red_200']};border-radius:6px;padding:8px 11px;margin-top:10px;
              font-size:10px;color:{C['red_dark']};font-weight:500;">
            1,000원짜리 팔려고 광고비 2,000원 쓴 격
        </div>
    </div>
    """, unsafe_allow_html=True)

with r2:
    st.markdown(f"""
    <div style="background:{C['teal_bg']};border-radius:10px;padding:14px 16px;min-height:240px;">
        <span style="background:{C['teal_mid']};color:#fff;font-size:10px;
              padding:2px 9px;border-radius:8px;">이유 2 — 자연매출 폭발</span>
        <p style="color:{C['teal_dark']};font-weight:500;margin:8px 0 6px;font-size:12px;">
            광고 없이 팔리기 시작했다</p>
        <p style="color:{C['teal_dark']};font-size:11px;line-height:1.7;opacity:0.9;">
            2주차까지 쌓인 판매량 137건과 리뷰 회복이 플랫폼 알고리즘을 움직였습니다.
            광고를 줄이자 자연 노출이 늘어나며 자연매출이 -330,900원에서
            1,781,300원으로 역전됐습니다. 자연매출은 광고비 0원이라 전부 이익입니다.
        </p>
        <div style="background:{C['teal_light']};border-radius:6px;padding:8px 11px;margin-top:10px;
              font-size:10px;color:{C['teal_dark']};font-weight:500;">
            2주차 손실은 씨앗 — 3주차 자연매출이 열매
        </div>
    </div>
    """, unsafe_allow_html=True)

with r3:
    st.markdown(f"""
    <div style="background:{C['purple_bg']};border-radius:10px;padding:14px 16px;
          min-height:240px;border:2px solid {C['purple_mid']};">
        <span style="background:{C['purple_mid']};color:#fff;font-size:10px;
              padding:2px 9px;border-radius:8px;">이유 3 — CVR 유지 (핵심)</span>
        <p style="color:{C['purple_dark']};font-weight:500;margin:8px 0 6px;font-size:12px;">
            클릭 {click_change_pct:.0f}%, 판매량은 {sales_change_pct:.0f}%뿐</p>
        <p style="color:{C['purple_mid']};font-size:11px;line-height:1.7;opacity:0.9;">
            광고비를 85% 줄이자 클릭수는 814 → 274로 급감했습니다.
            하지만 판매량은 108개 → 91개로 {sales_change_pct:.0f}%밖에 안 줄었습니다.
            CVR이 높게 유지돼 적게 들어왔지만 들어온 사람 대부분이 샀고,
            자연매출이 나머지를 채웠습니다.
        </p>
        <div style="background:{C['purple_200']};border-radius:6px;padding:8px 11px;margin-top:10px;
              font-size:10px;color:{C['purple_dark']};font-weight:500;">
            CVR이 손실을 막아준 보호막이었다
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── 주차별 지표 테이블 ────────────────────────────────────
st.divider()
st.markdown("#### 주차별 핵심 지표 비교표")
st.caption("2주차(빨강)와 3주차(초록) 대비를 주목하세요")

table_df = pd.DataFrame({
    "주차":          df["주차"],
    "순위":          df["순위"].apply(lambda v: f"{v}위"),
    "광고비(원)":    df["광고비"].apply(lambda v: f"{v:,}"),
    "클릭수":        df["클릭수"].astype(str),
    "CVR(%)":        df["cvr"].apply(lambda v: f"{float(v):.1f}%"),
    "자연매출(원)":  df["자연매출"].apply(lambda v: f"+{v:,}" if v > 0 else f"{v:,}"),
    "판매량":        df["판매량"].astype(str),
    "순이익(원)":    df["순이익"].apply(lambda v: f"+{v:,}" if v > 0 else f"{v:,}"),
})

# st.dataframe 은 숫자 열을 오른쪽 정렬하는 경우가 많아, 가운데 정렬은 인라인 HTML 표로 고정
_cell_base = (
    "text-align:center;vertical-align:middle;padding:12px 10px;"
    "border:1px solid #e2e8f0;font-size:14px;"
)
_th = "".join(
    f"<th style='{_cell_base}background:#f1f5f9;color:#334155;font-weight:600;'>"
    f"{html.escape(str(col))}</th>"
    for col in table_df.columns
)
_rows = []
for i in range(len(table_df)):
    row = table_df.iloc[i]
    row_extra = ""
    if i == 1:
        row_extra = f"background-color:{C['red_bg']};"
    elif i == 2:
        row_extra = f"background-color:{C['teal_bg']};font-weight:bold;"
    _tds = "".join(
        f"<td style='{_cell_base}{row_extra}'>{html.escape(str(row[col]))}</td>"
        for col in table_df.columns
    )
    _rows.append(f"<tr>{_tds}</tr>")
_table_html = f"""
<div style="overflow-x:auto;border-radius:10px;border:1px solid #e2e8f0;">
<table style="width:100%;border-collapse:collapse;"><thead><tr>{_th}</tr></thead>
<tbody>{"".join(_rows)}</tbody></table>
</div>
"""
st.markdown(_table_html, unsafe_allow_html=True)

# ── 최종 결론 ─────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f"""
<div style="background:{C['teal_bg']};border-radius:18px;padding:20px 22px 22px;
      border:1px solid rgba(29,158,117,0.22);">
    <span style="display:inline-block;background:{C['teal_mid']};color:#fff;font-size:11px;
          font-weight:600;padding:5px 12px;border-radius:999px;letter-spacing:-0.02em;">
        최종 결론 — 이 데이터가 말하는 것
    </span>
    <p style="color:{C['teal_dark']};font-weight:700;margin:14px 0 10px;font-size:17px;line-height:1.35;">
        광고비를 줄인 게 이익의 원인이 아닙니다
    </p>
    <div style="font-size:14px;color:{C['teal_dark']};line-height:1.85;opacity:0.95;">
        <p style="margin:0 0 14px 0;">
            <b style="font-weight:700;">2주차의 과투자</b>가 판매량과 리뷰를 쌓아 알고리즘을 움직였고,
            그 결과로 <b style="font-weight:700;">3주차에 자연매출이 폭발한 것</b>입니다.
        </p>
        <p style="margin:0 0 14px 0;">
            2주차 <b style="font-weight:700;">-{abs(w2['순이익']):,}원</b> 손실은
            3주차 자연매출 <b style="font-weight:700;">{w3['자연매출']:,}원</b>을 만든 씨앗이었습니다.
        </p>
        <p style="margin:0;">
            적절한 시점에 광고비를 줄이는 것과, 그 전에 충분한 판매량·리뷰를 쌓아두는 것 —
            이 두 가지 타이밍이 맞아떨어진 것이 이 역설의 진짜 이유입니다.
        </p>
    </div>
    <div style="background:{C['teal_light']};border-radius:10px;padding:14px 16px;margin-top:16px;
          text-align:center;font-size:14px;font-weight:700;color:{C['teal_dark']};line-height:1.5;">
        광고비는 언제나 줄여야 하는 게 아니라, 자연매출이 준비됐을 때 줄여야 합니다
    </div>
</div>
""", unsafe_allow_html=True)
