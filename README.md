AI Mock Interview Platform

An interactive AI-powered platform that helps users practice technical interviews, generate resumes, take mock tests, and track performance. Built using Flask, MySQL, and a fine-tuned Sentence-BERT model for semantic question matching.

🚀 Features
1. User Authentication

Secure signup & login system

User data stored in MySQL

Session management for personalized experience

2. AI Mock Interview

Generates domain-specific technical interview questions

Uses a fine-tuned SBERT model for accurate semantic matching

Provides instant, AI-evaluated answers & scoring

3. Resume Builder

Pre-designed resume templates

Users can fill information to auto-generate resumes

Two fully styled templates included

4. Mock Test System

Timed mock tests

Automatic evaluation

Stores user scores in database

5. History Tracking

Detailed mock test history

Past scores, attempted questions, timestamps

🏗 Tech Stack
Backend

Python

Flask

MySQL

SentenceTransformers (SBERT)

Frontend

HTML

CSS

JavaScript

Bootstrap

📂 Project Structure
AI-Mock-Interview/
│── app.py                # Main Flask application
│── requirements.txt      # Python dependencies
│── templates/            # HTML files (login, signup, dashboard, tests)
│── static/               # CSS, JS, images
│── sbert_finetuned/      # Fine-tuned Sentence-BERT model
│── dataset.csv           # Question dataset
│── ml_trainingques.csv   # Additional ML questions
│── database.db           # Local DB (if used)

⚙️ Setup Instructions
1. Create & activate virtual environment
python3 -m venv ai-mock-interview
source ai-mock-interview/bin/activate

2. Install dependencies
pip install -r requirements.txt

3. Start MySQL Server

Ensure MySQL is running on:

host: localhost
port: 3306
user: root
password: <your-password>

4. Run the application
python app.py


App will run at:

👉 http://127.0.0.1:5000/

🧠 Model Used

This project includes a fine-tuned SBERT model stored in sbert_finetuned/.
It improves question similarity and AI interview evaluation accuracy.
