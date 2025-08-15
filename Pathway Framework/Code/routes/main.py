from flask import Blueprint
from views.main import dashboard_view

main = Blueprint('main', __name__)
main.add_url_rule('/main','dashboard_view',dashboard_view)
