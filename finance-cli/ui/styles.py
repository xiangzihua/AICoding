"""全局视觉样式：参考“左侧筛选 + 顶部标题 + 简约标签页”的布局。"""

import streamlit as st


def render_global_styles():
    st.markdown(
        """
        <style>
          /* 收窄顶部留白，让标题更接近参考图 */
          .block-container {
            padding-top: 2.2rem;
            padding-bottom: 3rem;
            max-width: 1280px;
          }

          /* 左侧筛选栏：浅灰底、与内容区分隔 */
          [data-testid="stSidebar"] {
            background-color: #f3f4f6;
            border-right: 1px solid #e5e7eb;
          }
          [data-testid="stSidebar"] .block-container {
            padding-top: 2.4rem;
          }

          /* 大标题 */
          .app-title {
            display: flex;
            align-items: center;
            gap: 14px;
            margin: 0 0 1.1rem 0;
          }
          .app-title-icon {
            font-size: 2.5rem;
            line-height: 1;
          }
          .app-title-text {
            color: #1f2937;
            font-size: 2.5rem;
            font-weight: 700;
            letter-spacing: 0.02em;
          }

          /* 标签页：去掉多余装饰，选中项使用参考图中的红色下划线 */
          [data-baseweb="tab-list"] {
            gap: 1.6rem;
            border-bottom: 1px solid #e5e7eb;
          }
          [data-baseweb="tab"] {
            padding-left: 0;
            padding-right: 0;
            font-size: 1rem;
          }
          [data-baseweb="tab"][aria-selected="true"] {
            color: #c0392b;
          }
          [data-baseweb="tab-highlight"] {
            background-color: #c0392b;
          }

          /* 表单区域使用浅色边框卡片 */
          [data-testid="stForm"] {
            border: 1px solid #e5e7eb;
            border-radius: 10px;
            padding: 1.4rem 1.5rem 1.2rem;
          }

          /* 输入框底色与参考图一致 */
          .stNumberInput input,
          .stTextInput input,
          .stDateInput input {
            background-color: #eef0f3;
          }
          [data-baseweb="select"] > div {
            background-color: #eef0f3;
          }

          /* 按钮保持克制的描边样式 */
          .stButton > button[kind="primary"],
          .stFormSubmitButton > button[kind="primary"] {
            background-color: #ffffff;
            color: #374151;
            border: 1px solid #d1d5db;
          }
          .stButton > button[kind="primary"]:hover,
          .stFormSubmitButton > button[kind="primary"]:hover {
            background-color: #f9fafb;
            color: #111827;
            border-color: #9ca3af;
          }

          /* 指标卡片轻量化 */
          [data-testid="stMetric"] {
            background: #f9fafb;
            border: 1px solid #eef0f3;
            border-radius: 8px;
            padding: 0.8rem 1rem;
          }
        </style>
        """,
        unsafe_allow_html=True,
    )
