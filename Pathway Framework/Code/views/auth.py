from flask import (
    request, render_template, redirect, url_for,
    make_response
)
from db import get_db
import uuid, json
from datetime import datetime, timedelta

def login_view():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        conn = get_db()
        cur  = conn.cursor()
        cur.execute(
            "SELECT user_id,password,role,disabled "
            "FROM users WHERE username=%s",
            (username,)
        )
        user = cur.fetchone()

        if not user or user['password'] != password or user['disabled']=='1':
            return render_template('login.html', error='Bad credentials'), 401

        cur.execute(
            "SELECT level FROM roles WHERE name=%s",
            (user['role'],)
        )
        role_row = cur.fetchone()
        if not role_row:
            return render_template('login.html', error='Invalid role'), 401

        token = str(uuid.uuid4())
        expiration = datetime.utcnow() + timedelta(hours=1)
        cur.execute(
            "INSERT INTO sessions(token,user_id,role,level,expiration,data) "
            "VALUES(%s,%s,%s,%s,%s,%s)",
            (token, user['user_id'], user['role'], role_row['level'], expiration, json.dumps({}))
        )
        conn.commit()

        resp = make_response(redirect(url_for('main.dashboard_view')))
        resp.set_cookie('token', token, expires=expiration)
        return resp

    return render_template('login.html')


def logout_view():
    conn = get_db()
    cur  = conn.cursor()

    token = request.cookies.get('token')
    if token:
        cur.execute("DELETE FROM sessions WHERE token=%s", (token,))
        conn.commit()

    resp = make_response(redirect(url_for('auth.login_view')))
    resp.delete_cookie('token')

    cur.execute("DELETE FROM sessions WHERE expiration < NOW()")
    conn.commit()
    return resp
