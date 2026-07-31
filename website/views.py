from flask import Blueprint, render_template, url_for, request, flash, redirect, jsonify
from flask_login import login_required, current_user
from .models import User, Note, ContactMessage
from . import db
import json

# set the blueprint
views = Blueprint("views", __name__)


# default/home route
@views.route("/")
@views.route("/home")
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


# Note route
@views.route("/note", methods=['POST', 'GET'])
@login_required
def note():
    if request.method == 'POST':
        note = request.form.get('note')
        if len(note) < 1:
            flash("Note cannot be empty!", category='error')
        else:
            new_note = Note(data=note, user_id=current_user.id)
            db.session.add(new_note)
            db.session.commit()
            flash('Note added!', category='success')

    return render_template("note.html", user=current_user)

@views.route("/delete-note", methods=['POST'])
@login_required 
def delete_note(): 
    note_data = json.loads(request.data)
    note_id = note_data.get('noteId')

    note = db.session.get(Note, note_id)
    if note:
        if note.user_id == current_user.id:
            db.session.delete(note)
            db.session.commit()
            flash('Note deleted!', category='success')

    return jsonify({})

# Contact route
@views.route("/contact", methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')

        if len(message) < 5:
            flash('Message is too short!', category='error')
        else:
            # Associate user_id if user is logged in, otherwise None
            user_id = current_user.id if current_user.is_authenticated else None

            # Save contact message to DB
            new_message = ContactMessage(
                name=name,
                email=email,
                subject=subject,
                message=message,
                user_id=user_id
            )
            db.session.add(new_message)
            db.session.commit()

            flash('Your message has been sent successfully!', category='success')
            return redirect(url_for('views.contact'))

    return render_template("contact.html", user=current_user)