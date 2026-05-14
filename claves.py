import pyotp #generates one-time passwords
import sqlite3 #database for username/passwords
import hashlib #secure hashes and message digests
import uuid #for creating universally unique identifiers
from flask import Flask, request
app = Flask(__name__) #Be sure to use two underscores before and after "name"

db_name = 'evaluacion2.db'  

def init_db():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS USER_HASH 
                 (USERNAME TEXT PRIMARY KEY, HASH_PASS TEXT)''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return 'Bienvenido al Control de Credenciales - Evaluacion 2'

@app.route('/signup', methods=['POST'])
def signup():
    username = request.form.get('username')
    password = request.form.get('password')
    
    hash_p = hashlib.sha256(password.encode()).hexdigest()
    
    try:
        conn = sqlite3.connect(db_name)
        c = conn.cursor()
        c.execute("INSERT INTO USER_HASH (USERNAME, HASH_PASS) VALUES (?, ?)", (username, hash_p))
        conn.commit()
        return f"Usuario {username} registrado con exito.\n"
    except:
        return "Error: El usuario ya existe.\n"
    finally:
        conn.close()

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    hash_p = hashlib.sha256(password.encode()).hexdigest()
    
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("SELECT HASH_PASS FROM USER_HASH WHERE USERNAME = ?", (username,))
    result = c.fetchone()
    conn.close()
    
    if result and result[0] == hash_p:
        return "Login Exitoso\n"
    else:
        return "Fallo en el Login\n"

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, ssl_context='adhoc'