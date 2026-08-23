from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')

db = SQLAlchemy(app)

class Application(db.Model):
    __tablename__ = "applications"

    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(100), nullable=False)
    position = db.Column(db.String(100), nullable=False)
    job_link = db.Column(db.String(255), nullable=True)
    status = db.Column(db.String(100), nullable=False)
    date = db.Column(db.Date(), nullable=False)
    notes = db.Column(db.Text(), nullable=True)

@app.route('/add', methods=['GET', 'POST'])
def add_application():
    if request.method == 'POST':
        company = request.form.get('company')
        position = request.form.get('position')
        job_link = request.form.get('job_link')
        status = request.form.get('status')
        date = request.form.get('date')
        notes = request.form.get('notes')

        date = datetime.strptime(date, '%Y-%m-%d').date()

        application = Application()
        application.company = company
        application.position = position
        application.job_link = job_link
        application.status = status
        application.date = date
        application.notes = notes

        db.session.add(application)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('add_application.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_application(id):
    application = Application.query.filter_by(id=id).first()
    
    if request.method == 'POST':
        application.company = request.form.get('company')
        application.position = request.form.get('position')
        application.job_link = request.form.get('job_link')
        application.status = request.form.get('status')
        application.date = request.form.get('date')
        application.notes = request.form.get('notes')

        application.date = datetime.strptime(application.date, '%Y-%m-%d').date()

        db.session.commit()
        return redirect(url_for('index'))

    return render_template('edit_application.html', application=application)


@app.route('/delete/<int:id>', methods=['POST'])
def delete_application(id):
    application = Application.query.filter_by(id=id).first()
    if application:
        db.session.delete(application)
        db.session.commit()
    return redirect(url_for('index'))

@app.route('/')
def index():
    status = request.args.get('status')
    if status:
        applications = Application.query.filter_by(status=status).all()
    else:
        applications = Application.query.all()
    return render_template('index.html', applications=applications, status=status)

with app.app_context(): 
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)