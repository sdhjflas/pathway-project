from flask import Blueprint
from views.session_test import session_test_view, session_test_edit, session_test_update

session_test = Blueprint('session_test', __name__)
session_test.add_url_rule('/test',  'session_test_view',  session_test_view,  methods=['GET'])
session_test.add_url_rule('/test/edit',  'session_test_edit',  session_test_edit,  methods=['GET'])
session_test.add_url_rule('/test/update',  'session_test_update',  session_test_update,  methods=['POST'])
