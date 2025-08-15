from flask import Blueprint
from views.auth import login_view, logout_view

auth = Blueprint('auth', __name__)
auth.add_url_rule('/login',  'login_view',  login_view,  methods=['GET','POST'])
auth.add_url_rule('/logout', 'logout_view', logout_view)
