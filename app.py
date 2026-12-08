from flask import Flask, render_template, request, redirect, session
from db.DbConnector import DbConnector

app = Flask(__name__)
app.secret_key = 'iwu8q3yr893ry3982r32ur93ru93rioekopfw3'


@app.route('/')
def index():
    return redirect('/login')


@app.route('/login', methods=['GET', 'POST'])
def login():
    message = None
    if request.method == 'POST':
        login = request.form['login']
        passwd = request.form['passwd']

        dbc = DbConnector()
        dbc.cursor.execute("""
            SELECT u.id, u.login, r.abbr AS role
            FROM users u
            JOIN user_roles r ON u.user_role_id = r.id
            WHERE u.login = ? AND u.passwd = ?
        """, (login, passwd))
        user = dbc.cursor.fetchone()
        dbc.close()

        if user:
            session.clear()
            session['u_id'] = user[0]
            session['u_login'] = user[1]
            session['u_role'] = user[2]
            if user[2] == 'A':
                return redirect('/admin_dashboard')
            return redirect('/user_dashboard')

        message = 'Wrong login or password'

    return render_template('login.html', header='Login Page', message=message)


@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')


@app.route('/admin_dashboard')
def admin_dashboard():
    if session.get('u_role') != 'A':
        return '<h2>403 Access denied</h2>', 403
    return render_template('admin_dashboard.html', header='Admin Dashboard')


@app.route('/user_dashboard')
def user_dashboard():
    if session.get('u_role') != 'U':
        return '<h2>403 Access denied</h2>', 403
    return render_template('user_dashboard.html', header='User Dashboard')


if __name__ == '__main__':
    app.run(debug=True)