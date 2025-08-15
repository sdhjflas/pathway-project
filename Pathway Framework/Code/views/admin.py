from flask import render_template, g
from decorators import require_role
from models.users import list_users

@require_role('ADMIN')
def admin_view():
    users = list_users()
    print("Users:", users)
    return render_template('admin.html', user=g.identity, users=users)
