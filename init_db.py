import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'blog.db')

def init_db():
    """初始化数据库，创建表"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.executescript('''
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            category TEXT DEFAULT '默认',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        );
        
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL
        );
        
        INSERT OR IGNORE INTO categories (name) VALUES ('默认');
        INSERT OR IGNORE INTO categories (name) VALUES ('技术');
        INSERT OR IGNORE INTO categories (name) VALUES ('生活');
        INSERT OR IGNORE INTO categories (name) VALUES ('学习');
    ''')
    # 插入示例文章
    cursor.execute('''SELECT COUNT(*) FROM posts''')
    count = cursor.fetchone()[0]
    if count == 0:
        cursor.execute('''INSERT INTO posts (title, content, category) VALUES (?, ?, ?)''',
            ('欢迎来到我的博客', 
             '这是博客的第一篇文章。\n\n使用 **Markdown** 语法编写内容：\n\n- 支持 **粗体**、*斜体*\n- 支持列表\n- 支持 `代码块`\n\n```python\nprint("Hello Blog!")\n```',
             '默认'))
    conn.commit()
    conn.close()
    print(f"数据库初始化完成 ({DB_PATH})")

if __name__ == '__main__':
    init_db()
