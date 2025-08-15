#!/usr/bin/env python3
from flask import Flask, redirect, url_for, current_app
from db import get_db, init_app as init_db_cleanup
from session_manager import init_app as init_session

from routes.auth import auth
from routes.main import main
from routes.admin import admin
from routes.session_test import session_test


def create_app():
    app = Flask(__name__, static_folder='static', template_folder='templates')

    # Register blueprints
    app.register_blueprint(auth)
    app.register_blueprint(main)
    app.register_blueprint(admin)
    app.register_blueprint(session_test)

    # Per-request DB teardown & session hooks
    init_db_cleanup(app)
    init_session(app)

    # "/" navigates to login
    @app.route('/')
    def root():
        return redirect(url_for('auth.login_view'))

    # Teardown hook to log any Python exception that bubbles out
    @app.teardown_request
    def log_any_exception(exc):
        if exc:
            print("Exception during request")

    return app

if __name__ == '__main__':
    app = create_app()

    # Load roles once at startup
    try:
        with app.app_context():
            conn = get_db()
            cur  = conn.cursor()
            cur.execute("SELECT name, level FROM roles")
            roles = {}
            for r in cur.fetchall():
                roles[r['name']] = r['level']

            app.roles = roles
    except Exception:
        print("Error loading roles at startup")

    app.run(debug=True)
