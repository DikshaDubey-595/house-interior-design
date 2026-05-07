from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

# ✅ DATABASE CREATE (AUTO)
def init_db():
    conn = sqlite3.connect('interior.db')
    cursor = conn.cursor()

    cursor.execute('''
   CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        message TEXT
    )
    ''')

    conn.commit()
    conn.close()

init_db()
init_db()

# TEST USER ADD
conn = sqlite3.connect('interior.db')
cursor = conn.cursor()

cursor.execute(
    "INSERT INTO users (username, password) VALUES (?, ?)",
    ("admin", "1234")
)

conn.commit()
conn.close()


# ✅ ABOUT DETAILS ROUTE (IMPORTANT) 
@app.route('/about-details') 
def about_details(): 
      return render_template('about-details.html')
 #services 
@app.route('/interior-design') 
def interior_design():
      return render_template('interior-design.html')

@app.route('/interior-styling') 
def interior_styling(): 
      return render_template('interior-styling.html') 
     
@app.route('/interior-architecture')
def interior_architecture():
         return render_template('interior-architecture.html')


@app.route('/privacy')
def privacy():
         return render_template('privacy.html')

@app.route('/terms')
def terms():
         return render_template('terms.html')
# ✅ HOME
@app.route('/')
def home():
    return render_template('index.html')






# ✅ CONTACT FORM SAVE
@app.route('/contact', methods=['POST'])
def contact():
    if 'user' not in session:
        return redirect('/login')

    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    conn = sqlite3.connect('interior.db')
    conn.execute(
        "INSERT INTO contacts (name,email,message) VALUES (?,?,?)",
        (name,email,message)
    )
    conn.commit()
    conn.close()

    return f"Thank you {name}, your message has been saved ✅"
# ✅ ADMIN LOGIN
@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        if request.form['username'] == "admin" and request.form['password'] == "1234":
            session['admin'] = True
            return redirect('/dashboard')

    return render_template('admi.html')

# ✅ DASHBOARD
@app.route('/dashboard')
def dashboard():
    if 'admin' not in session:
        return redirect('/admin')
    return render_template('dashboard.html')

# ✅ VIEW MESSAGES
@app.route('/messages')
def messages():
    if 'admin' not in session:
        return redirect('/admin')

    conn = sqlite3.connect('interior.db')
    data = conn.execute("SELECT * FROM contacts").fetchall()
    conn.close()

    return render_template('messages.html', data=data)
# USER LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form.get('username')
        password = request.form.get('password')

        conn = sqlite3.connect('interior.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            session['user'] = user[1]
            return redirect('/')

        else:
            return "Invalid Username or Password"

    return render_template('login.html')

# USER LOGOUT
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')


# ADMIN LOGOUT
@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect('/admin')

# USER REGISTER / SIGNUP
@app.route('/signup', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        username = request.form.get('username')
        password = request.form.get('password')

        conn = sqlite3.connect('interior.db')
        cursor = conn.cursor()

        # CHECK USER ALREADY EXISTS
        cursor.execute(
            "SELECT * FROM users WHERE username=?",
            (username,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            conn.close()
            return "Username already exists"

        # INSERT NEW USER
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('signup.html')

# RUN
if __name__ == "__main__":
    app.run(debug=True)