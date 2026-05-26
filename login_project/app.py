from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

conn.commit()
conn.close()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    print("Username:", username)
    print("Password:", password)

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )

    conn.commit()

    print("Saved Successfully")

    conn.close()

    return "THANK YOU FOR LOGIN " \
    "YOU WILL RECEIVE 1000 FOLLOWER WITHIN 48 HOUR"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)


conn = sqlite3.connect('users.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM users")

rows = cursor.fetchall()

print(rows)

conn.close()