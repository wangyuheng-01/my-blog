# 简易博客系统

一个基于 Flask 的轻量博客 Web 应用，支持 Markdown 文章发布与管理。

## 功能

- ✅ 文章发布、编辑、删除
- ✅ Markdown 内容渲染
- ✅ 分类标签管理
- ✅ 文章归档（按时间分组）
- ✅ 分页浏览

## 技术栈

- **后端：** Python + Flask
- **数据库：** SQLite
- **前端：** Bootstrap + Jinja2 模板
- **工具：** Git, VS Code

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 初始化数据库

```bash
python init_db.py
```

### 3. 启动

```bash
python app.py
```

访问 http://localhost:5000

## 项目结构

```
my-blog/
├── app.py           # Flask 入口
├── models.py        # 数据模型
├── init_db.py       # 数据库初始化
├── templates/       # 前端模板
│   ├── base.html
│   ├── index.html
│   ├── post.html
│   └── edit.html
├── requirements.txt
└── README.md
```
