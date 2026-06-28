import os
import pymysql
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# 取得資料庫連線參數，如果是本地執行，會拿到預設值
DB_HOST = os.environ.get('DB_HOST', '127.0.0.1')
DB_PORT = int(os.environ.get('DB_PORT', 8625))
DB_USER = 'root'
DB_PASSWORD = 'root'
DB_NAME = 'cki101_db'

def get_db_connection():
    return pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        cursorclass=pymysql.cursors.DictCursor
    )

import time

def init_db():
    max_retries = 30
    for i in range(max_retries):
        try:
            conn = get_db_connection()
            with conn.cursor() as cursor:
                # 建立 users 資料表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS users (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(255) NOT NULL,
                        age INT NOT NULL
                    )
                ''')
            conn.commit()
            conn.close()
            print("Database initialized successfully!")
            return
        except Exception as e:
            print(f"Database initialization failed, retrying in 3 seconds... ({i+1}/{max_retries}) - Error: {e}")
            time.sleep(3)

# 在啟動前嘗試初始化資料庫
with app.app_context():
    init_db()

@app.route('/')
def hello_world():
    return '我是功能一'

@app.route('/user', methods=['GET'])
def user_page():
    return render_template('user.html')

@app.route('/api/user', methods=['GET'])
def get_users():
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM users")
            users = cursor.fetchall()
        conn.close()
        return jsonify(users), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/user', methods=['POST'])
def add_user():
    data = request.get_json()
    if not data or 'name' not in data or 'age' not in data:
        return jsonify({"error": "Missing name or age"}), 400
    
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            sql = "INSERT INTO users (name, age) VALUES (%s, %s)"
            cursor.execute(sql, (data['name'], data['age']))
            new_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return jsonify({"message": "User added successfully", "id": new_id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/user', methods=['DELETE'])
def delete_user():
    data = request.get_json()
    if not data or 'id' not in data:
        return jsonify({"error": "Missing user id"}), 400
        
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            sql = "DELETE FROM users WHERE id = %s"
            cursor.execute(sql, (data['id'],))
            affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        if affected_rows > 0:
            return jsonify({"message": "User deleted successfully"}), 200
        else:
            return jsonify({"error": "User not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
