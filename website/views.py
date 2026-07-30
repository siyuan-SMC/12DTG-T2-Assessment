from flask import Blueprint, render_template, url_for, request, flash, redirect, get_flashed_messages, jsonify
from .models import User, Note, Post, Comment
from flask_login import login_user, login_required, logout_user, current_user
from . import db
import json

# set the blueprint
views = Blueprint("views", __name__)


# default/home route
@views.route("/")
@views.route("/home")
# home route function
# returns home.html
def home():
    return render_template("home.html", user=current_user)
                                                                                                                                                                                                                                                               
# Card Set route
@views.route("/sets")
def sets():
    return render_template("sets.html", user=current_user)

# Keywords route
@views.route("/keywords")
def Keywords():
    return render_template("keywords.html", user=current_user)

# Contact route
@views.route("/note", methods=['POST', 'GET'])
@login_required
def contact():
    if request.method == 'POST':
        note = request.form.get('note')
        if len(note) < 1:
            flash("Comment field cannot be empty!")
        else:
            new_note = Note(data=note, user_id=current_user.id)
            db.session.add(new_note)
            db.session.commit()
            flash('Note added!', category='success')
    return render_template("note.html", user=current_user)


# delete note route
@views.route("/delete-note", methods=['POST'])
def detele_note():
    note = json.loads(request.data)
    noteId = note['noteId']
    note = Note.query.get(noteId)
    if note:
        if note.user_id == current_user.id:
            db.session.delete(note)
            db.session.commit()

    return jsonify({})

# create blog post route
@views.route("/create-post", methods=['GET', 'POST'])
@login_required
# create blog post route function
# returns create_post.html
def create_post():
    if request.method == "POST":
        title = request.form.get('title')
        content = request.form.get('content')

        if not title:
            flash('Title cannot be empty', category='error')
        elif not content:
            flash('Blog cannot be empty', category='error')
        else:
            post = Post(title=title, content=content, author=current_user.id)
            db.session.add(post)
            db.session.commit()
            flash('Post created!', category='success')
            return redirect(url_for("views.blog"))
    return render_template("create_post.html", user=current_user)

@views.route("/blog")
@login_required
# blog route function
# returns blog.html
def blog():
    posts = Post.query.order_by(Post.date.desc())
    return render_template("blog.html", user=current_user, posts=posts)


# Delete post route
@views.route("/delete-post/<id>")
@login_required
def delete_post(id):
    post = Post.query.filter_by(id=id).first()
    if not post:
        flash("Post does not exist", category="error")
    elif current_user.id != post.author:
        flash("You do not have permission to delete this post", category="error")
    else:
        db.session.delete(post)
        db.session.commit()
        flash('Post deleted!', category='success')
    return redirect(url_for("views.blog"))


# View user post route
@views.route("/posts/<username>")
@login_required
def posts(username):
    user = User.query.filter_by(username=username).first()
    if not user:
        flash("No user with that username exists", category="error")
        return redirect(url_for("views.blog"))
    posts = user.posts
    return render_template("posts.html", user=current_user, posts=posts, username=username)



# Delete post route
@views.route("/create-comment/<post_id>", methods=["POST"])
@login_required
def create_comment(post_id):
    text = request.form.get('text')
    if not text:
        flash("Comment cannot be empty", category="error")
    else:
        post = Post.query.filter_by(id=post_id)
        if post:
            comment = Comment(text=text, author=current_user.id, post_id=post_id)
            db.session.add(comment)
            db.session.commit()
            flash('Comment added!', category='success')
        else:
            flash("Post does not exist", category="error")
    return redirect(url_for("views.blog"))
