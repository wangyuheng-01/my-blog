import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), 'blog.db')

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

class PostModel:
    
    @staticmethod
    def get_all(page=1, size=10, category=None):
        conn = get_conn()
        cursor = conn.cursor()
        offset = (page - 1) * size
        
        if category and category != '全部':
            cursor.execute(
                "SELECT * FROM posts WHERE category=? ORDER BY created_at DESC LIMIT ? OFFSET ?",
                (category, size, offset)
            )
            posts = [dict(row) for row in cursor.fetchall()]
            cursor.execute("SELECT COUNT(*) as total FROM posts WHERE category=?", (category,))
            total = cursor.fetchone()['total']
        else:
            cursor.execute(
                "SELECT * FROM posts ORDER BY created_at DESC LIMIT ? OFFSET ?",
                (size, offset)
            )
            posts = [dict(row) for row in cursor.fetchall()]
            cursor.execute("SELECT COUNT(*) as total FROM posts")
            total = cursor.fetchone()['total']
        
        # 获取所有分类
        cursor.execute("SELECT name FROM categories")
        categories = [row['name'] for row in cursor.fetchall()]
        
        # 文章归档（按年月）
        cursor.execute("""
            SELECT strftime('%Y-%m', created_at) as ym, COUNT(*) as count 
            FROM posts GROUP BY ym ORDER BY ym DESC
        """)
        archives = [dict(row) for row in cursor.fetchall()]
        
        cursor.close()
        conn.close()
        return posts, total, categories, archives
    
    @staticmethod
    def get_by_id(post_id):
        conn = get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM posts WHERE id=?", (post_id,))
        post = cursor.fetchone()
        cursor.close()
        conn.close()
        return dict(post) if post else None
    
    @staticmethod
    def create(title, content, category):
        conn = get_conn()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO posts (title, content, category) VALUES (?, ?, ?)",
            (title, content, category)
        )
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return new_id
    
    @staticmethod
    def update(post_id, title, content, category):
        conn = get_conn()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE posts SET title=?, content=?, category=?, updated_at=CURRENT_TIMESTAMP WHERE id=?",
            (title, content, category, post_id)
        )
        conn.commit()
        affected = cursor.rowcount
        cursor.close()
        conn.close()
        return affected
    
    @staticmethod
    def delete(post_id):
        conn = get_conn()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM posts WHERE id=?", (post_id,))
        conn.commit()
        affected = cursor.rowcount
        cursor.close()
        conn.close()
        return affected
