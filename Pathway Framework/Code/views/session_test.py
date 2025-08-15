from flask import render_template, g, request, redirect, url_for
from decorators import require_role

@require_role('MANAGER')
def session_test_view():
    return render_template('session_test_view.html', text=g.session.get('testData', ''))

@require_role('MANAGER')
def session_test_edit():
    return render_template('session_test_edit.html', text=g.session.get('testData', ''))

@require_role('MANAGER')
def session_test_update():
    test_data = request.form.get('test_data')
    g.session['testData'] = test_data
    return redirect(url_for('session_test.session_test_view'))
    