from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

def get_db_connection():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

create_table()

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])

        conn = get_db_connection()
        try:
            conn.execute(
                'INSERT INTO users (username,email,password) VALUES (?,?,?)',
                (username,email,password)
            )
            conn.commit()
            return redirect(url_for('global_page'))
        except sqlite3.IntegrityError:
            flash('Пользователь уже существует!')
        finally:
            conn.close()
    return render_template('register.html')

@app.route('/global.html')
def global_page():
    return render_template('global.html')

if __name__ == '__main__':
    app.run(debug=True)
