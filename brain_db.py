import sqlite3

def init_db():
    """Creates the permanent AI brain database if it doesn't exist"""
    conn = sqlite3.connect('aiva_brain.db')
    c = conn.cursor()
    # Create table for long term facts
    c.execute('''CREATE TABLE IF NOT EXISTS memory (key TEXT PRIMARY KEY, value TEXT)''')
    conn.commit()
    conn.close()

def remember(key, value):
    """Saves a permanent fact into Aiva's database"""
    conn = sqlite3.connect('aiva_brain.db')
    c = conn.cursor()
    c.execute("REPLACE INTO memory (key, value) VALUES (?, ?)", (key, value))
    conn.commit()
    conn.close()

def recall(key):
    """Retrieves a fact from Aiva's database"""
    conn = sqlite3.connect('aiva_brain.db')
    c = conn.cursor()
    c.execute("SELECT value FROM memory WHERE key=?", (key,))
    result = c.fetchone()
    conn.close()
    return result[0] if result else None

# Initialize brain on startup
init_db()