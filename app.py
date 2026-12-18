import json

from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route('/')
def index():
    with open('blog_posts.json', 'r', encoding='utf-8') as file:
        blog_posts = json.load(file)
    return render_template('index.html', posts=blog_posts)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        with open('blog_posts.json', 'r', encoding='utf-8') as file:
            blog_posts = json.load(file)

        new_id = max((post['id'] for post in blog_posts), default=0) + 1
        new_post = {
            "id": new_id,
            "author": request.form.get('author'),
            "title": request.form.get('title'),
            "content": request.form.get('content')
        }

        blog_posts.append(new_post)

        with open('blog_posts.json', 'w', encoding='utf-8') as file:
            json.dump(blog_posts, file, indent=4, ensure_ascii=False)

        return redirect('/')

    return render_template('add.html')

@app.route('/delete/<int:post_id>', methods=['GET', 'POST'])
def delete(post_id):
    with open('blog_posts.json', 'r', encoding='utf-8') as file:
        blog_posts = json.load(file)

    blog_posts = [post for post in blog_posts if post['id'] != post_id]

    with open('blog_posts.json', 'w', encoding='utf-8') as file:
        json.dump(blog_posts, file, indent=4, ensure_ascii=False)

    return redirect('/')

def fetch_post_by_id(post_id):
    with open('blog_posts.json', 'r', encoding='utf-8') as file:
        blog_posts = json.load(file)
    for post in blog_posts:
        if post['id'] == post_id:
            return post
    return None


@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    post = fetch_post_by_id(post_id)
    if post is None:
        return "Post not found", 404

    if request.method == 'POST':
        with open('blog_posts.json', 'r', encoding='utf-8') as file:
            blog_posts = json.load(file)

        for p in blog_posts:
            if p['id'] == post_id:
                p['author'] = request.form.get('author')
                p['title'] = request.form.get('title')
                p['content'] = request.form.get('content')
                break

        with open('blog_posts.json', 'w', encoding='utf-8') as file:
            json.dump(blog_posts, file, indent=4, ensure_ascii=False)

        return redirect('/')

    return render_template('update.html', post=post)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)