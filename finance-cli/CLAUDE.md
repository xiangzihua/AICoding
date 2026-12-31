# CLAUDE.md — 个人记账本项目说明

本文件用于帮助开发者和 AI 编程助手快速理解项目。修改代码前请先阅读「代码约定」。

## 项目简介

一个本地运行的个人记账 Web 工具，基于 Python + Streamlit + SQLite，包含三个功能：

1. **添加账目**：金额、分类、日期、备注，通过网页表单录入
2. **账目列表**：按月份、分类筛选，表格展示，显示总笔数与总支出；可直接在列表下方选择账目并确认删除
3. **分类统计**：按月份查看 6 个分类的柱状图、笔数、金额合计与占比

预设分类：餐饮、交通、购物、娱乐、居住、其他。

## 技术栈与环境

- Python 3.12（3.9+ 应可运行）
- Streamlit（Web 界面）
- pandas（表格数据与汇总）
- SQLite3（Python 内置，无需安装数据库服务）

## 目录结构与职责

```
finance-cli/
├── app.py                  # 入口：页面配置、初始化数据库、组装 3 个标签页
├── config.py               # 常量：CATEGORIES、DB_PATH、页面标题/图标
├── db.py                   # 数据库层（单文件）：连接、建表、增删查、汇总 SQL
├── ui/
│   ├── __init__.py
│   ├── add_form.py         # 「添加账目」标签页（单列表单）
│   ├── expense_list.py     # 「账目列表」标签页（表格、列表内删除）
│   ├── statistics.py       # 「分类统计」标签页
│   ├── filters.py          # 左侧公共月份/分类筛选栏
│   └── styles.py           # 全局 CSS（侧边栏、标题、标签页、表单）
├── requirements.txt
├── expenses.db             # 运行时自动生成，已被 .gitignore 忽略
└── CLAUDE.md
```

调用方向：

```
app.py → ui/*.py → db.py → SQLite
config.py 被各层共享
```

## 本地运行

```powershell
cd D:\PracticalCode\AICoding\finance-cli
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

浏览器访问 `http://localhost:8501`。若端口被占用：

```powershell
python -m streamlit run app.py --server.port 8502
```

## 数据库设计

表 `expenses`：

| 字段 | 类型 | 说明 |
|---|---|---|
| id | INTEGER PK AUTOINCREMENT | 账目 ID，删除时使用 |
| amount | REAL NOT NULL | 金额，必须 > 0（有 CHECK 约束） |
| category | TEXT NOT NULL | 分类，取值见 config.CATEGORIES |
| expense_date | TEXT NOT NULL | 日期，格式 `YYYY-MM-DD` |
| note | TEXT | 备注，默认空字符串 |
| created_at | TEXT NOT NULL | 创建时间 `YYYY-MM-DD HH:MM:SS` |

月份筛选使用 `substr(expense_date, 1, 7) = 'YYYY-MM'`。

## db.py 函数清单

| 函数 | 作用 |
|---|---|
| `get_connection()` | 创建连接，`row_factory=sqlite3.Row` |
| `init_db()` | 建表（IF NOT EXISTS），应用启动时调用 |
| `add_expense(amount, category, expense_date, note="")` | 新增并返回新 ID，含参数校验 |
| `query_expenses(month=None, category=None)` | 条件查询，返回中文列名 DataFrame |
| `get_expense_by_id(expense_id)` | 按 ID 查单条，返回 dict 或 None |
| `delete_expense(expense_id)` | 删除，返回受影响行数 |
| `get_month_options()` | 已有月份列表（降序） |
| `category_summary(month=None)` | 分类汇总，补齐无支出的分类 |

## 代码约定

1. **SQL 只写在 `db.py`**；`ui/` 中不出现 SQL 或 sqlite3 调用。
2. **每个标签页一个文件**，对外只暴露 `render_xxx_tab()`，由 `app.py` 组装；左侧筛选在 `filters.py`，样式集中在 `styles.py`。
3. **分类只在 `config.py` 的 `CATEGORIES` 中维护**，不要在其他文件硬编码。
4. 所有 SQL 使用 **参数化查询 `?`**，禁止用 f-string 拼接用户输入。
5. 数据库连接使用 `with get_connection() as conn:`，确保自动提交/回滚与关闭。
6. 日期统一用 `YYYY-MM-DD` 字符串入库；金额入库前转为 `float` 并保留正数校验。
7. UI 文案使用中文，金额展示保留两位小数。
8. 新增功能时优先扩展 `db.py` 函数 + `ui/` 新模块，避免把逻辑堆进 `app.py`。

## 后续可扩展方向（当前未实现）

- 账目编辑功能
- 预算设置与超支提醒
- 导出 Excel / CSV
- 饼图、趋势折线图
- 多用户与数据隔离
