from flask import Flask, render_template, redirect, url_for, request, flash
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from forms import RegistrationForm, LoginForm, NoteForm
from models import User, users, notes
from flask_bcrypt import Bcrypt

app = Flask(__name__)
app.secret_key = 'supersecretkey'
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
bcrypt = Bcrypt(app)

@login_manager.user_loader
def load_user(user_id):
    return users.get(int(user_id))

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        user_id = len(users) + 1
        user = User(user_id, form.username.data, form.password.data)
        users[user_id] = user
        flash('Account created successfully! Please login.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        for user in users.values():
            if user.username == form.username.data and user.check_password(form.password.data):
                login_user(user)
                flash('Logged in successfully!', 'success')
                return redirect(url_for('index'))
        flash('Login Failed. Check username and password.', 'danger')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully!', 'info')
    return redirect(url_for('login'))

@app.route('/')
@login_required
def index():
    user_notes = notes.get(current_user.id, {})
    return render_template('index.html', notes=user_notes)

@app.route('/add', methods=['GET', 'POST'])
@login_required
def add_note():
    form = NoteForm()
    if form.validate_on_submit():
        user_notes = notes.setdefault(current_user.id, {})
        note_id = len(user_notes) + 1
        user_notes[note_id] = {'title': form.title.data, 'content': form.content.data}
        flash('Note added!', 'success')
        return redirect(url_for('index'))
    return render_template('add_note.html', form=form)

@app.route('/delete/<int:note_id>')
@login_required
def delete_note(note_id):
    user_notes = notes.get(current_user.id, {})
    if note_id in user_notes:
        del user_notes[note_id]
        flash('Note deleted!', 'warning')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)