from functools import wraps
from flask import g, redirect, url_for, current_app

def require_role(role_name):
    def decorator(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            if not hasattr(g, 'identity'):
                return redirect(url_for('auth.login_view'))

            level = current_app.roles[role_name]
            if level is None or g.identity['level'] > level:
                return redirect(url_for('main.dashboard_view'))

            return f(*args, **kwargs)
        return wrapped
    return decorator
