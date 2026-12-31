"""标签页 2：展示筛选后的账目，并直接删除选中的账目。"""

import streamlit as st

from db import delete_expense, get_expense_by_id, query_expenses

# 删除成功后的一次性提示；版本号用于删除后重建选择框/确认框
FLASH_KEY = "list_delete_flash"
VERSION_KEY = "list_delete_version"


def _expense_option_label(record):
    """下拉框中每一条账目的展示文字。"""
    note = record["note"] or "无备注"
    return (
        f"ID {record['id']} ｜ {record['expense_date']} ｜ {record['category']} "
        f"｜ ¥{record['amount']:.2f} ｜ {note}"
    )


def _render_delete_section(df):
    """在列表下方提供“选择账目 → 确认删除”的操作区。"""
    st.divider()
    with st.expander("🗑️ 删除当前列表中的账目", expanded=False):
        st.caption("从当前筛选结果中选择要删除的账目，确认后删除，无需手动输入 ID。")

        # 每次删除成功后递增版本号，让选择框/确认框以新 key 重建，
        # 避免在组件已渲染后修改其 session_state。
        version = st.session_state.get(VERSION_KEY, 0)
        select_key = f"list_delete_select_{version}"
        confirm_key = f"list_delete_confirm_{version}"

        # 用 ID 作为 value，显示完整账目信息，避免同一日期/金额时难以区分
        options = [int(value) for value in df["ID"].tolist()]

        def format_func(expense_id):
            row = df[df["ID"] == expense_id].iloc[0]
            note = row["备注"] or "无备注"
            return (
                f"ID {expense_id} ｜ {row['日期']} ｜ {row['分类']} "
                f"｜ ¥{row['金额（元）']:.2f} ｜ {note}"
            )

        selected_id = st.selectbox(
            "选择要删除的账目",
            options,
            format_func=format_func,
            key=select_key,
        )

        record = get_expense_by_id(selected_id)
        if record is None:
            st.error("该账目可能已被删除，请刷新页面后重试。")
            return

        st.warning(f"即将删除：{_expense_option_label(record)}")

        confirmed = st.checkbox("我已确认，删除后不可恢复", key=confirm_key)
        if st.button("确认删除", type="primary", key=f"list_delete_button_{version}"):
            if not confirmed:
                st.warning("请先勾选确认框。")
                return

            affected = delete_expense(selected_id)
            if affected > 0:
                st.session_state[FLASH_KEY] = f"已删除 ID 为 {selected_id} 的账目。"
                st.session_state[VERSION_KEY] = version + 1
                st.rerun()
            else:
                st.error("删除失败：该账目可能已经被删除，请重新选择。")


def render_list_tab(month=None, category=None):
    st.subheader("账目列表")

    # 显示上一次删除成功的提示（rerun 后仍可见，且只显示一次）
    flash = st.session_state.pop(FLASH_KEY, None)
    if flash:
        st.success(flash)

    df = query_expenses(month=month, category=category)

    if df.empty:
        st.info("当前筛选条件下还没有账目，去「添加账目」记一笔吧。")
        return

    total_amount = df["金额（元）"].sum()
    metric_col1, metric_col2 = st.columns(2)
    metric_col1.metric("总笔数", f"{len(df)} 笔")
    metric_col2.metric("总支出", f"¥ {total_amount:,.2f}")

    st.dataframe(
        df,
        hide_index=True,
        column_config={
            "金额（元）": st.column_config.NumberColumn(format="%.2f"),
        },
    )

    _render_delete_section(df)
