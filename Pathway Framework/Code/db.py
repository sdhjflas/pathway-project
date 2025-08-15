import pymysql
from flask import g

def get_db():
    if not hasattr(g, 'db'):
        g.db = pymysql.connect(
            host='localhost',
            user='admin',
            password='adminmysqlpassword',
            database='PATHWAY',
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=False
        )
    return g.db

def close_db(e=None):
    db_conn = g.pop('db', None)
    if db_conn:
        db_conn.close()

def init_app(app):
    app.teardown_appcontext(close_db)
