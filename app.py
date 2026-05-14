from flask import Flask, render_template, request, redirect, session, g
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

DATABASE = 'interior.db'

# ✅ SINGLE DB CONNECTION (FIX)
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE, timeout=10)
    return g.db

# ✅ AUTO CLOSE DB
@app.teardown_appcontext
def close_db(error):
    db = g.pop('db', None)
    if db is not None:
        db.close()

# ✅ DATABASE INIT
def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        message TEXT
    )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS staff (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        role TEXT,
        email TEXT,
        phone TEXT
    )''')

    conn.commit()
    conn.close()

init_db()

# ================= ROUTES =================

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/full-home')
def full_home():
    return render_template("full_home.html")

@app.route('/kitchen')
def kitchen():
    return render_template("kitchen.html")

@app.route('/wardrobe')
def wardrobe():
    return render_template("wardrobe.html")

@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

@app.route('/terms')
def terms():
    return render_template('terms.html')

@app.route('/about-details')
def about_details():
    return render_template('about-details.html')

# ================= CONTACT =================

@app.route('/contact', methods=['POST'])
def contact():
    if 'user' not in session:
        return redirect('/login')

    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    conn = get_db()
    conn.execute(
        "INSERT INTO contacts (name,email,message) VALUES (?,?,?)",
        (name, email, message)
    )
    conn.commit()

    return f"Thank you {name}, your message has been saved ✅"

# ================= ADMIN =================

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        username = request.form.get('username','').strip()
        password = request.form.get('password','').strip()

        if username == "admin" and password == "1234":
            session['admin'] = True
            return redirect('/dashboard')

        return "Invalid Login"

    return render_template('admi.html')

@app.route('/dashboard')
def dashboard():
    if 'admin' not in session:
        return redirect('/admin')

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM contacts")
    total_messages = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    return render_template(
        'dashboard.html',
        total_messages=total_messages,
        total_users=total_users
    )

@app.route('/messages')
def messages():
    if 'admin' not in session:
        return redirect('/admin')

    conn = get_db()
    data = conn.execute("SELECT * FROM contacts").fetchall()

    return render_template('messages.html', contacts=data)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect('/admin')

# ================= STAFF =================

@app.route('/add-staff', methods=['GET', 'POST'])
def add_staff():
    if 'admin' not in session:
        return redirect('/admin')

    if request.method == 'POST':
        name = request.form['name']
        role = request.form['role']
        email = request.form['email']
        phone = request.form['phone']

        conn = get_db()
        conn.execute(
            "INSERT INTO staff (name, role, email, phone) VALUES (?,?,?,?)",
            (name, role, email, phone)
        )
        conn.commit()

        return redirect('/staff')

    return render_template('add_staff.html')

@app.route('/staff')
def staff():
    if 'admin' not in session:
        return redirect('/admin')

    conn = get_db()
    data = conn.execute("SELECT * FROM staff").fetchall()

    return render_template('staff.html', staff=data)

@app.route('/delete-staff/<int:id>')
def delete_staff(id):
    if 'admin' not in session:
        return redirect('/admin')

    conn = get_db()
    conn.execute("DELETE FROM staff WHERE id=?", (id,))
    conn.commit()

    return redirect('/staff')

# ================= USER =================
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':

        username = request.form.get('username','').strip().lower()
        password = request.form.get('password','').strip()

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE LOWER(TRIM(username))=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()

        if user:
            session['user'] = user[1]
            return redirect('/')
        else:
            return "Invalid Username or Password"

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

@app.route('/register', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':

        username = request.form.get('username', '').strip().lower()
        password = request.form.get('password', '').strip()

        # validation
        if not username or not password:
            return "❌ Username or password empty"

        try:
            conn = get_db()
            cursor = conn.cursor()

            # check user exists
            cursor.execute(
                "SELECT * FROM users WHERE username=?",
                (username,)
            )

            if cursor.fetchone():
                return "❌ Username already exists"

            # insert user
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )

            conn.commit()
            return redirect('/login')

        except Exception as e:
            print("ERROR:", e)
            return "❌ Server error (check terminal)"

    return render_template('signup.html')
@app.route('/blog1')
def blog1():
    return render_template('blog1.html')

@app.route('/blog2')
def blog2():
    return render_template('blog2.html')

@app.route('/blog3')
def blog3():
    return render_template('blog3.html')
@app.route('/blog4')
def blog4():
    return render_template('blog4.html')
# ================= RUN =================

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)