import sqlite3

def init_db():
    conn = sqlite3.connect("chat_logs.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS logs (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 user_msg TEXT,
                 bot_reply TEXT
                 )""")
    conn.commit()
    conn.close()

def log_interaction(user_msg, bot_reply):
    conn = sqlite3.connect("chat_logs.db")
    c = conn.cursor()
    c.execute("INSERT INTO logs (user_msg, bot_reply) VALUES (?, ?)", (user_msg, bot_reply))
    conn.commit()
    conn.close()

init_db()
