"""标签页 1：添加账目。"""

from datetime import date

import streamlit as st

from config import CATEGORIES
from db import add_expense


def render_add_tab():
    st.subheader("添加账目")

    # 单列布局与参考图一致；clear_on_submit 方便连续记账
    with st.form("add_expense_form", clear_on_submit=True):
        amount = st.number_input(
            "金额",
            min_value=0.01,
            step=10.0,
            format="%.2f",
            help="必须大于 0，最多保留两位小数",
        )
        category = st.selectbox("分类", CATEGORIES)
        expense_date = st.date_input("日期", value=date.today())
        note = st.text_input("备注", max_chars=100, placeholder="可选")

        submitted = st.form_submit_button("添加")

    if submitted:
        try:
            new_id = add_expense(
                amount=amount,
                category=category,
                expense_date=expense_date.strftime("%Y-%m-%d"),
                note=note,
            )
            st.success(f"已添加！这笔账目的 ID 是 **{new_id}**，可在「账目列表」中查看。")
        except ValueError as exc:
            st.error(f"添加失败：{exc}")
