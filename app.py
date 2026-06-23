from flask import Flask, render_template, request, jsonify, redirect, url_for
from models import PostModel
import markdown
import re

app = Flask(__name__)
app.secret_key = 'my-blog-secret-key-2026'

def md_to_html(text):
    """将 Markdown 文本渲染为 HTML"""
    extensions = ['fenced_code', 'codehilite', 'tables']
    return markdown.markdown(text, extensions=extensions)

@app.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    category = request.args.get('cat', '')
    posts, total, categories, archives = PostModel.get_all(page=page, category=category)
    total_pages = (total + 9) // 10 if total else 1
    return render_template('index.html', posts=posts, page=page, total_pages=total_pages,
                         categories=categories, current_cat=category, archives=archives)

@app.route('/post/<int:post_id>')
def view_post(post_id):
    post = PostModel.get_by_id(post_id)
    if not post:
        return "文章不存在", 404
    post['html_content'] = md_to_html(post['content'])
    _, _, categories, archives = PostModel.get_all(page=1, size=1)
    return render_template('post.html', post=post, categories=categories, archives=archives)

@app.route('/new', methods=['GET', 'POST'])
def new_post():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        category = request.form.get('category', '默认')
        if not title:
            return jsonify({"error": "标题不能为空"}), 400
        post_id = PostModel.create(title, content, category)
        return redirect(url_for('view_post', post_id=post_id))
    _, _, categories, _ = PostModel.get_all(page=1, size=1)
    return render_template('edit.html', post=None, categories=categories)

@app.route('/edit/<int:post_id>', methods=['GET', 'POST'])
def edit_post(post_id):
    post = PostModel.get_by_id(post_id)
    if not post:
        return "文章不存在", 404
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        category = request.form.get('category', '默认')
        if not title:
            return jsonify({"error": "标题不能为空"}), 400
        PostModel.update(post_id, title, content, category)
        return redirect(url_for('view_post', post_id=post_id))
    _, _, categories, _ = PostModel.get_all(page=1, size=1)
    return render_template('edit.html', post=post, categories=categories)

@app.route('/delete/<int:post_id>')
def delete_post(post_id):
    PostModel.delete(post_id)
    return redirect(url_for('index'))

@app.route('/api/posts', methods=['GET'])
def api_posts():
    page = request.args.get('page', 1, type=int)
    posts, total, _, _ = PostModel.get_all(page=page)
    return jsonify({
        "data": [dict(p) for p in posts],
        "total": total,
        "page": page
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)
