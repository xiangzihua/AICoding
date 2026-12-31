"""标签页 3：分类统计（柱状图 + 带占比的统计表）。"""

import streamlit as st

from db import category_summary


def render_stats_tab(month=None):
    st.subheader("分类统计")

    summary = category_summary(month=month)
    total = summary["金额（元）"].sum()

    if total == 0:
        st.info("当前月份还没有支出数据，添加账目后这里会自动生成统计。")
        return

    st.metric("总支出", f"¥ {total:,.2f}")

    st.markdown("#### 各分类支出金额")
    chart_data = summary.set_index("分类")[["金额（元）"]]
    st.bar_chart(chart_data)

    # 计算占比并拼到统计表中
    table = summary.copy()
    table["占比"] = table["金额（元）"].apply(
        lambda value: f"{value / total * 100:.1f}%" if total else "0.0%"
    )
    table = table.sort_values("金额（元）", ascending=False).reset_index(drop=True)

    st.markdown("#### 统计表")
    st.dataframe(
        table,
        hide_index=True,
        column_config={
            "金额（元）": st.column_config.NumberColumn(format="%.2f"),
        },
    )
