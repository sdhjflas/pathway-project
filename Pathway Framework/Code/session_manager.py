from flask import g, request, redirect, url_for, current_app
from datetime import datetime, timedelta
from db import get_db
import json

def init_app(app):
    @app.before_request
    def load_session():
        if request.endpoint in (
            'auth.login_view','auth.logout_view','root'
        ) or request.path.startswith('/static'):
            return

        hdr = request.headers.get('Authorization','')
        if hdr.startswith('Bearer '):
            token = hdr.split(None,1)[1]
        else:
            token = request.cookies.get('token')

        if not token:
            return redirect(url_for('auth.login_view'))

        conn = get_db()
        cur  = conn.cursor()
        cur.execute(
            "SELECT user_id,role,level,expiration,data "
            "FROM sessions WHERE token=%s",
            (token,)
        )
        row = cur.fetchone()

        if not row or row['expiration'] < datetime.now():
            return redirect(url_for('auth.login_view'))

        data = json.loads(row['data'] or '{}')

        cur.execute(
            "SELECT username FROM users WHERE user_id=%s",
            (row['user_id'],)
        )
        user = cur.fetchone()

        g.identity = {
            'user_id': row['user_id'],
            'role': row['role'],
            'level': row['level'],
            'username': user['username'] if user else None,
            'token': token
        }
        g.session = data
        current_app.logger.info(
            " Session loaded for %s (level %s)",
            g.identity['username'],
            g.identity['level']
        )

    @app.after_request
    def save_session(response):
        if hasattr(g, 'identity'):
            conn = get_db()
            cur  = conn.cursor()
            exp  = datetime.now() + timedelta(hours=1)
            cur.execute(
                "UPDATE sessions SET expiration=%s,data=%s WHERE token=%s",
                (exp, json.dumps(g.session), g.identity['token'])
            )
            conn.commit()
        return response
