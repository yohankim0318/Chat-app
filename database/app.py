from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask import render_template, redirect, request, url_for

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///events.db'

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))
    role = db.Column(db.String(20))

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    description = db.Column(db.Text)
    date = db.Column(db.String(50))
    location = db.Column(db.String(100))


class Registration(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    event_id = db.Column(db.Integer)

@app.route('/create')
def create_page():
    return render_template('create_event.html')


@app.route('/create_event', methods=['POST'])
def create_event():
    title = (request.form.get('title') or '').strip()
    if title:
        db.session.add(Event(title=title))
        db.session.commit()
    return redirect(url_for('create_page'))

@app.route('/events')
def get_events():
    events = Event.query.all()
    return render_template('events.html', events=events)


@app.route('/')
def index():
    return redirect(url_for('create_page'))

@app.route('/register', methods=['POST'])
def register():
    event_id = request.form['event_id']

    registration = Registration(
        user_id=1,   # temporary
        event_id=event_id
    )

    db.session.add(registration)
    db.session.commit()

    return "Registered!"


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)