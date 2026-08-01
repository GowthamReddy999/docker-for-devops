from flask import Flask, jsonify
from flask_cors import CORS
import pymysql
import time
import os

app = Flask(__name__)
CORS(app)

connection = None

while connection is None:

    try:

        connection = pymysql.connect(

            host="mysql",
            user="root",
            password="root",
            database="devops"

        )

        print("Connected to MySQL")

    except:

        print("Waiting for MySQL...")

        time.sleep(5)

cursor = connection.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS users(

id INT AUTO_INCREMENT PRIMARY KEY,

name VARCHAR(100)

)

""")

connection.commit()

cursor.execute("SELECT COUNT(*) FROM users")

count = cursor.fetchone()[0]

if count == 0:

    cursor.execute("""

    INSERT INTO users(name)

    VALUES

    ('Gowtham'),

    ('Rahul'),

    ('Kiran')

    """)

    connection.commit()


@app.route("/users")

def users():

    cursor.execute("SELECT * FROM users")

    rows = cursor.fetchall()

    data=[]

    for row in rows:

        data.append({

            "id":row[0],

            "name":row[1]

        })

    return jsonify(data)


@app.route("/write")

def write():

    os.makedirs("/app/data",exist_ok=True)

    with open("/app/data/log.txt","a") as f:

        f.write("Docker Compose Working\n")

    return "Written to Docker Volume"

@app.route("/api")
def api():
    return jsonify({
        "message": "Hello from Backend",
        "status": "Success"
    })


if __name__=="__main__":

    app.run(host="0.0.0.0",port=5000)