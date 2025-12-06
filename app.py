from flask import Flask, render_template, request, redirect, url_for, flash, session, send_file, jsonify
import mysql.connector
import random
from sentence_transformers import SentenceTransformer, util
from flask_bcrypt import Bcrypt
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from fpdf import FPDF
from transformers import pipeline
import os


app = Flask(__name__)
app.secret_key = "supersecretkey"

# MySQL Database Config
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "ai_qna"
}

# Load the trained SBERT model
model_path = "sbert_finetuned"  # Update this if your model is saved elsewhere
sbert_model = SentenceTransformer(model_path)

bcrypt = Bcrypt(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

class User(UserMixin):
    def __init__(self, id, username, email):
        self.id = id
        self.username = username
        self.email = email

@login_manager.user_loader
def load_user(user_id):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, email FROM users WHERE id = %s", (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return User(user_data[0], user_data[1], user_data[2]) if user_data else None

# Home Route
@app.route("/")
def home():
    return render_template("index.html")

# Signup Route
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        try:
            cursor.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                           (username, email, hashed_password))
            conn.commit()
            flash("Signup successful! You can now login.", "success")
            return redirect(url_for("login"))
        except mysql.connector.IntegrityError:
            flash("Email already exists!", "danger")
        finally:
            conn.close()

    return render_template("signup.html")

# Login Route
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, email, password FROM users WHERE email = %s", (email,))
        user_data = cursor.fetchone()
        conn.close()

        if user_data and bcrypt.check_password_hash(user_data[3], password):
            user = User(user_data[0], user_data[1], user_data[2])
            login_user(user)
            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid email or password!", "danger")

    return render_template("login.html")

# Dashboard Route
@app.route("/dashboard")
@login_required
def dashboard():
    user_id = current_user.id

    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    # Fetch total score for each test attempt
    cursor.execute("""
        SELECT SUM(score) AS total_score, DATE(test_date) 
        FROM mock_tests 
        WHERE user_id = %s 
        GROUP BY DATE(test_date) 
        ORDER BY test_date DESC
    """, (user_id,))

    scores = cursor.fetchall()  # Fetch results as a list of tuples
    conn.close()

    return render_template("dashboard.html", username=current_user.username, scores=scores)


# Logout Route
@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out successfully!", "info")
    return redirect(url_for("home"))


# Route to start the mock test setup
@app.route("/mock_test", methods=["GET", "POST"])
@login_required
def mock_test():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    # Get available categories
    cursor.execute("SELECT DISTINCT category FROM questions")
    categories = [row[0] for row in cursor.fetchall()]
    conn.close()

    if request.method == "POST":
        selected_categories = request.form.getlist("categories")
        num_questions = int(request.form["num_questions"])

        # Store selections in session
        session["mock_test_categories"] = selected_categories
        session["mock_test_num_questions"] = num_questions

        return redirect(url_for("start_mock_test"))

    return render_template("mock_test.html", categories=categories)

# Route to start the mock test
@app.route("/start_mock_test")
@login_required
def start_mock_test():
    selected_categories = session.get("mock_test_categories", [])
    num_questions = session.get("mock_test_num_questions", 10)

    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    # Fetch random questions based on category selection
    placeholders = ", ".join(["%s"] * len(selected_categories))
    cursor.execute(f"""
        SELECT id, question, answer FROM questions 
        WHERE category IN ({placeholders}) 
        ORDER BY RAND() 
        LIMIT %s
    """, (*selected_categories, num_questions))

    questions = cursor.fetchall()
    conn.close()

    # Store questions in session
    session["mock_test_questions"] = [{"id": q[0], "question": q[1], "answer": q[2]} for q in questions]

    return render_template("start_mock_test.html", questions=session["mock_test_questions"])

# Route to submit the mock test
@app.route("/submit_mock_test", methods=["POST"])
@login_required
def submit_mock_test():
    user_id = current_user.id
    user_answers = request.form

    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    total_score = 0

    for q_id, user_answer in user_answers.items():
        question = next(q for q in session["mock_test_questions"] if str(q["id"]) == q_id)
        correct_answer = question["answer"]

        # Compute similarity score using SBERT
        user_embedding = sbert_model.encode(user_answer, convert_to_tensor=True)
        correct_embedding = sbert_model.encode(correct_answer, convert_to_tensor=True)
        similarity_score = util.pytorch_cos_sim(user_embedding, correct_embedding).item()  # Cosine similarity

        # Normalize similarity score (0 to 1)
        score = round(similarity_score, 2)
        total_score += score

        # Store results in database
        cursor.execute("""
            INSERT INTO mock_tests (user_id, category, question, answer, user_answer, score, test_date)
            VALUES (%s, %s, %s, %s, %s, %s, NOW())
        """, (user_id, session["mock_test_categories"][0], question["question"], correct_answer, user_answer, score))

    conn.commit()
    conn.close()

    flash(f"Mock test submitted! Your score: {total_score}/{len(user_answers)}", "success")
    return redirect(url_for("dashboard"))

@app.route("/history")
@login_required
def history():
    user_id = current_user.id

    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    # Fetch detailed history of all test attempts
    cursor.execute("""
        SELECT category, question, answer, user_answer, score, test_date
        FROM mock_tests
        WHERE user_id = %s
        ORDER BY test_date DESC
    """, (user_id,))

    history_data = cursor.fetchall()
    conn.close()

    return render_template("history.html", username=current_user.username, history_data=history_data)

@app.route("/marks_history")
@login_required
def markshistory():
    user_id = current_user.id

    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    # Fetch detailed history of all test attempts, grouped by date
    cursor.execute("""
        SELECT 
            DATE(test_date) AS test_date, 
            SUM(score) AS total_score
        FROM 
            mock_tests
        WHERE 
            user_id = %s
        GROUP BY 
            DATE(test_date)
        ORDER BY 
            test_date DESC
    """, (user_id,))

    history_data = cursor.fetchall()
    conn.close()

    # Format the history data for display
    formatted_history = []
    for row in history_data:
        formatted_history.append({
            "test_date": row[0].strftime("%Y-%m-%d"),
            "total_score": row[1]
        })

    return render_template("marks_history.html", username=current_user.username, history_data=formatted_history)

@app.route('/resume_1')
def resume_1():
    return render_template("resume_1.html")

@app.route('/resume_2')
def resume_2():
    return render_template("resume_2.html")

@app.route('/resume_template')
def resume_template():
    return render_template("resume_template.html")

if __name__ == "__main__":
    app.run(debug=True)
