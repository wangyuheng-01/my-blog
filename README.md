# 📝 个人博客系统 (My Blog)

基于 **Flask + SQLite** 的轻量级个人博客 Web 应用，支持 Markdown 文章发布与管理。

## 功能特性

- ✅ **文章管理** — 发布、编辑、删除文章
- ✅ **Markdown 渲染** — 支持代码高亮、表格、标题等 Markdown 语法
- ✅ **分类管理** — 文章按分类组织，侧边栏快速筛选
- ✅ **时间归档** — 按年月自动归档文章
- ✅ **分页浏览** — 首页文章分页展示
- ✅ **RESTful API** — 提供 JSON 数据接口

## 技术栈

| 层级 | 技术 |
|------|------|
| 后端框架 | Python Flask 3.x |
| 数据库 | SQLite |
| Markdown | Python-Markdown |
| 前端 | Bootstrap 5 + Jinja2 模板 |

## 快速启动

```bash
# 1. 安装依赖
pip install flask>=3.0.0 markdown

# 2. 初始化数据库（首次运行，会创建含示例文章的 blog.db）
python init_db.py

# 3. 启动服务
python app.py

# 4. 浏览器访问
http://localhost:5001
```

## 项目结构

```
my-blog/
├── app.py           # Flask 主入口 & 路由
├── models.py        # 数据模型
├── init_db.py       # 数据库初始化
├── requirements.txt # 依赖清单
├── blog.db          # SQLite 数据库（自动生成）
├── templates/       # 前端模板
│   ├── base.html    # 主布局
│   ├── index.html   # 首页（文章列表+侧边栏）
│   ├── post.html    # 文章详情页
│   └── edit.html    # 编辑文章页
└── README.md
```

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/posts` | 获取文章列表（支持分页） |
