from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import random
import sqlite3

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ===============================
# DATABASE SETUP (SQLITE)
# ===============================
def init_db():
    conn = sqlite3.connect("vertifarm.db")
    cursor = conn.cursor()

    # Feedback table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            message TEXT,
            rating TEXT
        )
    """)

    # Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()

@app.route('/register', methods=['POST'])
def register():
    data = request.json

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    conn = sqlite3.connect("vertifarm.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, password)
        )
        conn.commit()
        return jsonify({"message": "User registered successfully"})
    except:
        return jsonify({"error": "User already exists"})

    finally:
        conn.close()


@app.route('/login', methods=['POST'])
def login():
    data = request.json

    email = data.get("email")
    password = data.get("password")

    conn = sqlite3.connect("vertifarm.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"error": "Invalid credentials"})

# ===============================
# HOME
# ===============================
@app.route('/')
def home():
    return render_template('index.html')


# ===============================
# AI ANALYSIS
# ===============================
@app.route('/analyze', methods=['POST'])
def analyze():
    if 'image' not in request.files:
        return jsonify({"error": "No image uploaded"})

    file = request.files['image']
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    responses = [
        {
            "diagnosis": "Leaf Yellowing",
            "cause": "Overwatering causing root rot",
            "solution": "Reduce watering and improve drainage",
            "recovery": "7-10 days",
            "prevention": "Check soil moisture before watering"
        },
        {
            "diagnosis": "Dry Leaves",
            "cause": "Underwatering",
            "solution": "Increase watering frequency",
            "recovery": "3-5 days",
            "prevention": "Maintain consistent watering schedule"
        },
        {
            "diagnosis": "Leaf Spots",
            "cause": "Possible fungal infection",
            "solution": "Remove affected leaves and use fungicide",
            "recovery": "5-7 days",
            "prevention": "Avoid overwatering and improve airflow"
        }
    ]

    return jsonify(random.choice(responses))


# ===============================
# FEEDBACK (SQLITE)
# ===============================
@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    data = request.json

    conn = sqlite3.connect("vertifarm.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO feedback (name, email, message, rating) VALUES (?, ?, ?, ?)",
        (data.get("name"), data.get("email"), data.get("message"), data.get("rating"))
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Feedback stored successfully"})


# ===============================
# RUN
# ===============================
if __name__ == '__main__':
    app.run(debug=True)