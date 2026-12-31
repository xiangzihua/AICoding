"""数据库层：连接、建表、账目增删查、分类汇总。

所有 SQL 都集中在这个文件里，界面层（ui/）不直接写 SQL。
"""

import sqlite3
from datetime import datetime

import pandas as pd

from config import CATEGORIES, DB_PATH

# 查询结果统一的中文列名，界面直接展示即可
DISPLAY_COLUMNS = {
    "id": "ID",
    "expense_date": "日期",
    "category": "分类",
    "amount": "金额（元）",
    "note": "备注",
}


def get_connection():
    """创建一个 SQLite 连接，查询结果可以像字典一样按列名取值。"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """启动时调用：数据表不存在则创建。"""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL CHECK (amount > 0),
                category TEXT NOT NULL,
                expense_date TEXT NOT NULL,
                note TEXT DEFAULT '',
                created_at TEXT NOT NULL
            )
            """
        )


def add_expense(amount, category, expense_date, note=""):
    """新增一笔账目，返回新记录的 ID。

    参数:
        amount: 金额（正数）
        category: 分类，必须在 CATEGORIES 中
        expense_date: 日期字符串，格式 YYYY-MM-DD
        note: 备注，可为空
    """
    if amount is None or float(amount) <= 0:
        raise ValueError("金额必须大于 0")
    if category not in CATEGORIES:
        raise ValueError(f"无效分类：{category}")
    # 校验日期格式，避免存入无法按月份筛选的脏数据
    datetime.strptime(expense_date, "%Y-%m-%d")

    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO expenses (amount, category, expense_date, note, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (float(amount), category, expense_date, (note or "").strip(), created_at),
        )
        return cursor.lastrowid


def query_expenses(month=None, category=None):
    """按月份（YYYY-MM）和分类筛选账目，返回按日期、ID 倒序的 DataFrame。

    month 或 category 为 None / 空字符串时表示不限制。
    """
    sql = "SELECT id, amount, category, expense_date, note FROM expenses WHERE 1 = 1"
    params = []

    if month:
        # expense_date 以 YYYY-MM 开头，即可匹配该月全部日期
        sql += " AND substr(expense_date, 1, 7) = ?"
        params.append(month)
    if category:
        sql += " AND category = ?"
        params.append(category)

    sql += " ORDER BY expense_date DESC, id DESC"

    with get_connection() as conn:
        df = pd.read_sql_query(sql, conn, params=params)

    return df.rename(columns=DISPLAY_COLUMNS)


def get_expense_by_id(expense_id):
    """按 ID 查询单条账目，返回 dict；不存在时返回 None。"""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, amount, category, expense_date, note FROM expenses WHERE id = ?",
            (expense_id,),
        ).fetchone()
    return dict(row) if row else None


def delete_expense(expense_id):
    """按 ID 删除账目，返回受影响的行数（0 表示 ID 不存在）。"""
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        return cursor.rowcount


def get_month_options():
    """返回数据库中已有的月份列表（YYYY-MM，降序），用于筛选下拉框。"""
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT DISTINCT substr(expense_date, 1, 7) AS month
            FROM expenses
            ORDER BY month DESC
            """
        ).fetchall()
    return [row["month"] for row in rows]


def category_summary(month=None):
    """按分类汇总笔数和金额，返回 DataFrame（分类、笔数、金额合计）。

    会补齐没有账目的分类（金额为 0），保证柱状图始终有 6 个分类。
    """
    sql = """
        SELECT category, COUNT(*) AS count, SUM(amount) AS total
        FROM expenses
    """
    params = []
    if month:
        sql += " WHERE substr(expense_date, 1, 7) = ?"
        params.append(month)
    sql += " GROUP BY category"

    with get_connection() as conn:
        df = pd.read_sql_query(sql, conn, params=params)

    # 以 6 个预设分类为基准补齐缺失项
    base = pd.DataFrame({"category": CATEGORIES})
    if df.empty:
        base["count"] = 0
        base["total"] = 0.0
    else:
        base = base.merge(df, on="category", how="left").fillna({"count": 0, "total": 0.0})

    base["count"] = base["count"].astype(int)
    base["total"] = base["total"].round(2)
    return base.rename(
        columns={"category": "分类", "count": "笔数", "total": "金额（元）"}
    )
