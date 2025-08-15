from flask import Blueprint
from views.admin import admin_view

admin = Blueprint('admin', __name__)
admin.add_url_rule('/admin','admin_view',admin_view)
