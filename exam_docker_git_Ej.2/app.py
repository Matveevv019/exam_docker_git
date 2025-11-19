import psycopg2
from flask import Flask

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        dbname='testdb',
        user ='postgres',
        password='postgres',
        host='db',
        port=5432
    )

@app.route('/')
def index():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS visitas (id SERIAL PRIMARY KEY);')
    cur.execute('INSERT INTO visitas DEFAULT VALUES;')
    conn.commit()

    cur.execute('SELECT COUNT(*) FROM visitas;')
    count = cur.fetchone()[0]

    cur.close()
    conn.close()
    return f'Número de visitas registradas: {count}'

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)