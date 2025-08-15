from flask import render_template, g

def dashboard_view():
    return render_template('dashboard.html', identity=g.identity)
