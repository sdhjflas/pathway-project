from db import get_db

def list_users():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users order by username")
    users = cursor.fetchall()
    cursor.close()
    return users