import streamlit as st
import pandas as pd
from urllib.parse import quote


# =========================
# 网页设置
# =========================

st.set_page_config(
    page_title="日本旅行计划",
    page_icon="🇯🇵",
    layout="centered"
)


# =========================
# 读取行程数据
# =========================

df = pd.read_csv("data/itinerary.csv")
hotels_df = pd.read_csv("data/hotels.csv")


# =========================
# 全局样式
# 自动跟随系统浅色 / 深色模式
# =========================

st.markdown(
    """
    <style>

    /* ========================================
       浅色模式
       ======================================== */

    :root {
        --hero-start: rgba(255, 235, 238, 0.95);
        --hero-end: rgba(255, 250, 245, 0.95);

        --soft-border: rgba(180, 140, 140, 0.18);

        --tag-bg: rgba(255, 235, 238, 0.85);

        --nav-bg: rgba(255, 255, 255, 0.90);
        --nav-hover: rgba(240, 240, 240, 0.96);
        --nav-border: rgba(120, 120, 120, 0.25);

        --footer-start: rgba(248, 248, 248, 0.95);
        --footer-end: rgba(255, 238, 242, 0.85);

        --soft-shadow: rgba(0, 0, 0, 0.06);
        --nav-shadow: rgba(0, 0, 0, 0.10);
    }


    /* ========================================
       深色模式
       自动跟随电脑 / 浏览器系统设置
       ======================================== */

    @media (prefers-color-scheme: dark) {

        :root {
            --hero-start: rgba(64, 45, 51, 0.96);
            --hero-end: rgba(31, 31, 35, 0.96);

            --soft-border: rgba(255, 200, 210, 0.12);

            --tag-bg: rgba(76, 52, 59, 0.88);

            --nav-bg: rgba(40, 40, 44, 0.92);
            --nav-hover: rgba(58, 58, 63, 0.96);
            --nav-border: rgba(255, 255, 255, 0.12);

            --footer-start: rgba(36, 36, 40, 0.96);
            --footer-end: rgba(60, 43, 49, 0.92);

            --soft-shadow: rgba(0, 0, 0, 0.25);
            --nav-shadow: rgba(0, 0, 0, 0.30);
        }
    }


    /* ========================================
       顶部 Banner
       ======================================== */

    .travel-hero {
        padding: 26px 18px;
        margin-bottom: 22px;

        text-align: center;

        background:
            linear-gradient(
                135deg,
                var(--hero-start),
                var(--hero-end)
            );

        border-radius: 20px;

        border:
            1px solid var(--soft-border);

        box-shadow:
            0 5px 18px var(--soft-shadow);
    }

    .travel-hero-title {
        font-size: 30px;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .travel-hero-date {
        font-size: 15px;
        opacity: 0.75;
        margin-bottom: 5px;
    }

    .travel-hero-route {
        font-size: 17px;
        font-weight: 500;
    }


    /* ========================================
       城市标签
       ======================================== */

    .city-tag {
        display: inline-block;

        padding: 5px 12px;
        margin-bottom: 8px;

        border-radius: 999px;

        background: var(--tag-bg);

        border:
            1px solid var(--soft-border);

        font-size: 12px;
        font-weight: 600;
        letter-spacing: 1px;
    }


    /* ========================================
       左右翻页按钮
       ======================================== */

    .day-nav {
        position: fixed;

        top: 50%;
        transform: translateY(-50%);

        z-index: 9999;

        width: 44px;
        height: 70px;

        display: flex;
        align-items: center;
        justify-content: center;

        text-decoration: none !important;

        font-size: 34px;
        font-weight: 500;

        color: inherit !important;

        background: var(--nav-bg);

        border:
            1px solid var(--nav-border);

        border-radius: 14px;

        box-shadow:
            0 2px 10px var(--nav-shadow);

        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);

        transition:
            background 0.15s ease,
            transform 0.15s ease;
    }

    .day-nav-left {
        left: 10px;
    }

    .day-nav-right {
        right: 10px;
    }

    .day-nav:hover {
        background: var(--nav-hover);

        transform:
            translateY(-50%)
            scale(1.05);
    }


    /* ========================================
       DAY END
       ======================================== */

    .day-end {
        display: flex;
        align-items: center;

        gap: 14px;

        margin-top: 30px;
        margin-bottom: 30px;

        font-size: 11px;
        font-weight: 600;

        letter-spacing: 2px;

        opacity: 0.45;

        white-space: nowrap;
    }

    .day-end span {
        height: 1px;

        background: currentColor;

        flex: 1;

        opacity: 0.35;
    }


    /* ========================================
       网页底部
       ======================================== */

    .travel-footer {
        margin-top: 38px;
        margin-bottom: 20px;

        padding: 22px 16px;

        text-align: center;

        background:
            linear-gradient(
                135deg,
                var(--footer-start),
                var(--footer-end)
            );

        border:
            1px solid var(--soft-border);

        border-radius: 18px;

        box-shadow:
            0 4px 14px var(--soft-shadow);

        font-size: 15px;
        font-weight: 500;

        opacity: 0.9;
    }

    .travel-footer-sub {
        margin-top: 6px;

        font-size: 14px;

        opacity: 0.7;
    }


    /* ========================================
       手机端
       ======================================== */

    @media (max-width: 600px) {

        .travel-hero {
            padding: 22px 14px;

            border-radius: 16px;
        }

        .travel-hero-title {
            font-size: 26px;
        }

        .travel-hero-date {
            font-size: 14px;
        }

        .travel-hero-route {
            font-size: 16px;
        }


        .day-nav {
            width: 36px;
            height: 58px;

            font-size: 28px;

            border-radius: 12px;
        }

        .day-nav-left {
            left: 4px;
        }

        .day-nav-right {
            right: 4px;
        }

    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================
# 城市中英文对应
# =========================

city_names = {
    "Osaka": "大阪",
    "Kyoto": "京都",
    "Tokyo": "东京",
    "Chofu": "调布",
    "Yamanashi": "富士山・山梨",
    "Chiba": "千叶"
}


# =========================
# 城市标签
# =========================

city_tag_names = {
    "Osaka": "OSAKA · 大阪",
    "Kyoto": "KYOTO · 京都",
    "Tokyo": "TOKYO · 东京",
    "Chofu": "CHOFU · 调布",
    "Yamanashi": "FUJI · 富士山",
    "Chiba": "CHIBA · 千叶"
}


# =========================
# 每日行程标题
# =========================

day_titles = {
    1: "落地大阪・城市初体验",
    2: "USJ 环球影城一日游",
    3: "大阪城・转场京都",
    4: "京都古都精华一日游",
    5: "京都告别・东京花火夜",
    6: "富士山经典一日游",
    7: "东京经典 City Walk",
    8: "东京收尾・朋友再会"
}


# =========================
# 每日概览
# =========================

day_summaries = {
    1: "🧳 抵达＋休整　⭐ 心斋桥・道顿堀优先　⚪ 黑门市场・难波八阪看时间体力",
    2: "🔥 USJ 全天核心日　🎢 其他项目全部为环球让路",
    3: "🏯 大阪城 → 🚆 转场京都　🌙 晚上祇园鸭川看体力",
    4: "⭐ 清水寺・伏见稻荷・金阁寺优先　⚪ 岚山看时间体力",
    5: "🚄 京都 → 东京　🎆 18:15 调布花火　⚠️ 下午不加东京景点",
    6: "🗻 富士山一日游　⭐ 新仓山・忍野八海・河口湖优先",
    7: "⭐ 浅草・明治神宫・涩谷优先　🌇 SHIBUYA SKY　⚪ 上野和新宿可砍",
    8: "✈️ 14:55 成田 T1 起飞　🧳 以顺利去机场为最高优先级"
}


# =========================
# 行程类型图标
# =========================

category_icons = {
    "Transport": "🚆",
    "Hotel": "🏨",
    "Attraction": "📍",
    "Food": "🍽️",
    "Activity": "🎯",
    "Event": "🎆"
}


# =========================
# 行程优先级
# =========================

priority_labels = {
    "Fixed": "🔒 固定",
    "Must": "⭐ 必去",
    "Flexible": "🟢 灵活",
    "Optional": "⚪ 可选"
}


# =========================
# 网页顶部 Banner
# =========================

st.markdown(
    """
<div class="travel-hero">
    <div class="travel-hero-title">🇯🇵 日本旅行计划</div>
    <div class="travel-hero-date">2026年9月8日 — 9月15日</div>
    <div class="travel-hero-route">大阪 → 京都 → 东京</div>
</div>
""",
    unsafe_allow_html=True
)


# =========================
# 选择旅行日期
# =========================

day_options = sorted(df["day"].unique())


# 从网址读取 ?day=
try:

    url_day = int(
        st.query_params.get(
            "day",
            day_options[0]
        )
    )

except (ValueError, TypeError):

    url_day = day_options[0]


# 防止网址出现不存在的 Day
if url_day not in day_options:
    url_day = day_options[0]


# =========================
# 下拉菜单修改日期时更新网址
# =========================

def update_day_url():

    st.query_params["day"] = (
        st.session_state.day_selector
    )


selected_day = st.selectbox(
    "📅 选择日期",
    day_options,
    index=day_options.index(url_day),
    format_func=lambda x:
        f"第 {x} 天 · {day_titles.get(x, '')}",
    key="day_selector",
    on_change=update_day_url
)


# =========================
# 前一天 / 后一天
# =========================

current_index = day_options.index(
    selected_day
)


previous_day = (
    day_options[current_index - 1]
    if current_index > 0
    else None
)


next_day = (
    day_options[current_index + 1]
    if current_index < len(day_options) - 1
    else None
)


left_button = ""

if previous_day is not None:

    left_button = (
        f'<a class="day-nav day-nav-left" '
        f'href="?day={previous_day}" '
        f'target="_self">‹</a>'
    )


right_button = ""

if next_day is not None:

    right_button = (
        f'<a class="day-nav day-nav-right" '
        f'href="?day={next_day}" '
        f'target="_self">›</a>'
    )


# 注意：
# 这里故意不缩进 HTML，
# 防止 Markdown 把 <a> 当成代码显示。

st.markdown(
    left_button + right_button,
    unsafe_allow_html=True
)


# =========================
# 读取当天数据
# =========================

day_data = df[
    df["day"] == selected_day
].copy()


# =========================
# 当天日期
# =========================

date = pd.to_datetime(
    day_data.iloc[0]["date"]
)

date_text = (
    f"{date.month}月{date.day}日"
)


# =========================
# 城市标签
# =========================

main_city = day_data.iloc[0]["city"]

city_tag = city_tag_names.get(
    main_city,
    main_city
)


st.markdown(
    f'<div class="city-tag">{city_tag}</div>',
    unsafe_allow_html=True
)


# =========================
# 当天标题
# =========================

st.header(
    f"第 {selected_day} 天 · {date_text}"
)


st.subheader(
    day_titles.get(
        selected_day,
        ""
    )
)


st.info(
    day_summaries.get(
        selected_day,
        ""
    )
)


# =========================
# 当天城市
# =========================

cities = [
    city_names.get(city, city)
    for city in day_data["city"].unique()
]


st.caption(
    f"📍 {' → '.join(cities)}"
)


st.divider()


# =========================
# 当日行程
# =========================

for _, row in day_data.iterrows():

    start_time = row["start_time"]
    end_time = row["end_time"]

    category = row["category"]
    priority = row["priority"]


    # -------------------------
    # 时间
    # -------------------------

    if pd.isna(start_time):

        time_text = "待定"

    elif pd.notna(end_time):

        time_text = (
            f"{start_time} - {end_time}"
        )

    else:

        time_text = start_time


    # -------------------------
    # 图标
    # -------------------------

    icon = category_icons.get(
        category,
        "📌"
    )


    # -------------------------
    # 优先级
    # -------------------------

    priority_text = priority_labels.get(
        priority,
        priority
    )


    # =========================
    # 行程卡片
    # =========================

    with st.container(border=True):

        st.markdown(
            f"**{priority_text}　{time_text}**"
        )


        st.markdown(
            f"### {icon} {row['event']}"
        )


        # -------------------------
        # 门票
        # -------------------------

        if (
            "ticket" in row.index
            and pd.notna(row["ticket"])
        ):

            st.caption(
                f"🎟️ {row['ticket']}"
            )


        # -------------------------
        # 交通
        # -------------------------

        if (
            "transport" in row.index
            and pd.notna(row["transport"])
        ):

            st.caption(
                f"🚆 {row['transport']}"
            )


        # -------------------------
        # 备注
        # -------------------------

        if (
            "notes" in row.index
            and pd.notna(row["notes"])
        ):

            st.write(
                row["notes"]
            )


        # =========================
        # Google Maps
        # =========================

        maps_url = None


        # CSV 有准确 map_url
        if (
            "map_url" in row.index
            and pd.notna(row["map_url"])
            and str(row["map_url"]).strip() != ""
        ):

            maps_url = str(
                row["map_url"]
            ).strip()


        # 否则根据 address 搜索
        elif (
            "address" in row.index
            and pd.notna(row["address"])
            and str(row["address"]).strip() != ""
        ):

            address = str(
                row["address"]
            ).strip()


            maps_url = (
                "https://www.google.com/maps/search/"
                f"?api=1&query={quote(address)}"
            )


        # -------------------------
        # 地图按钮
        # -------------------------

        if maps_url:

            st.link_button(
                "🗺️ Google Maps 导航",
                maps_url,
                use_container_width=True
            )


# =========================
# 当日结束
# =========================

st.markdown(
    f"""
<div class="day-end">
    <span></span>
    <div>DAY {selected_day} · END</div>
    <span></span>
</div>
""",
    unsafe_allow_html=True
)


# =========================
# 今晚住宿
# =========================

selected_date = pd.to_datetime(
    day_data.iloc[0]["date"]
)


hotels_df["check_in"] = pd.to_datetime(
    hotels_df["check_in"]
)


hotels_df["check_out"] = pd.to_datetime(
    hotels_df["check_out"]
)


tonight_hotel = hotels_df[
    (
        hotels_df["check_in"]
        <= selected_date
    )
    &
    (
        hotels_df["check_out"]
        > selected_date
    )
]


st.subheader(
    "🏨 今晚住宿"
)


# =========================
# 有住宿
# =========================

if not tonight_hotel.empty:

    hotel = tonight_hotel.iloc[0]

    hotel_name = hotel["hotel_name"]
    address = hotel["address"]


    with st.container(border=True):

        st.markdown(
            f"### {hotel_name}"
        )


        st.caption(
            f"📍 {address}"
        )


        query = (
            f"{hotel_name}, {address}"
        )


        hotel_maps_url = (
            "https://www.google.com/maps/search/"
            f"?api=1&query={quote(query)}"
        )


        st.link_button(
            "🗺️ Google Maps 导航",
            hotel_maps_url,
            use_container_width=True
        )


# =========================
# 没有住宿
# =========================

else:

    st.info(
        "✈️ 今日返程，无住宿"
    )


# =========================
# 网页底部
# =========================

st.markdown(
    """
<div class="travel-footer">
    <div>Osaka · Kyoto · Tokyo</div>
    <div class="travel-footer-sub">またね、日本。</div>
</div>
""",
    unsafe_allow_html=True
)