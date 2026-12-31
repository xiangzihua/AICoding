"""项目级常量配置。想增加/修改消费分类，只需要改这里。"""

from pathlib import Path

# 预设的 6 个消费分类
CATEGORIES = ["餐饮", "交通", "购物", "娱乐", "居住", "其他"]

# SQLite 数据库文件路径（固定在项目根目录）
DB_PATH = Path(__file__).resolve().parent / "expenses.db"

# 页面基础信息（保留常量供其他脚本/测试引用；界面标题与图标见 app.py）
PAGE_TITLE = "记账工具"
PAGE_ICON = "📒"
