"""个人记账本入口。

启动方式：
    python -m streamlit run app.py
"""

import streamlit as st

from config import PAGE_ICON, PAGE_TITLE
from db import init_db
from ui.add_form import render_add_tab
from ui.expense_list import render_list_tab
from ui.filters import render_sidebar_filters
from ui.statistics import render_stats_tab
from ui.styles import render_global_styles

st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON, layout="wide")

# 首次运行自动建表
init_db()

# 左侧公共筛选栏（与参考布局一致）
month, category = render_sidebar_filters()
render_global_styles()

# 顶部标题
st.markdown(
    f"""
    <div class="app-title">
        <span class="app-title-icon">{PAGE_ICON}</span>
        <span class="app-title-text">{PAGE_TITLE}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_add, tab_list, tab_stats = st.tabs(["添加账目", "账目列表", "分类统计"])

with tab_add:
    render_add_tab()
with tab_list:
    render_list_tab(month=month, category=category)
with tab_stats:
    render_stats_tab(month=month)
