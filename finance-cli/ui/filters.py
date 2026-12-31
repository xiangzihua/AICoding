"""左侧公共筛选栏：月份同时作用于列表和统计，分类仅作用于账目列表。"""

import streamlit as st

from config import CATEGORIES
from db import get_month_options

ALL = "全部"


def render_sidebar_filters():
    """渲染侧边栏筛选条件，返回 (month, category)；选择“全部”时对应值为 None。"""
    with st.sidebar:
        st.header("筛选")

        months = get_month_options()
        month_choice = st.selectbox("月份", [ALL] + months, key="filter_month")
        category_choice = st.selectbox("分类", [ALL] + CATEGORIES, key="filter_category")

        st.caption("数据保存在本地 expenses.db，不会上传到网络。")

    month = None if month_choice == ALL else month_choice
    category = None if category_choice == ALL else category_choice
    return month, category
