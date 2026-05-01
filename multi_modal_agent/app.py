from flask import Flask, render_template, request
import sqlite3
from datetime import datetime
import os

from agents.intent_agent import detect_intent
from agents.qa_agent import generate_answer
from agents.escalation_agent import check_escalation
from utils.ocr import extract_text_from_image

app = Flask(__name__)
DB_PATH = "database/db.sqlite3"

# 初始化数据库
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_input TEXT,
            input_type TEXT,
            intent TEXT,
            response TEXT,
            status TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            processed_at TIMESTAMP,
            escalation_flag INTEGER,
            processing_time REAL
        )
    """)
    conn.commit()
    conn.close()

init_db()

# 获取最近10条历史记录
def get_recent_history():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT user_input, response, status FROM tickets ORDER BY created_at DESC LIMIT 10")
    rows = cursor.fetchall()
    conn.close()
    history = [{"user_input": r[0], "response": r[1], "status": r[2]} for r in rows]
    return history

@app.route("/", methods=["GET", "POST"])
def index():
    response = None
    if request.method == "POST":
        input_type = request.form.get("input_type")
        user_input = request.form.get("user_input")
        start_time = datetime.now()

        # 多模态处理
        if input_type == "image" and 'file' in request.files:
            file = request.files['file']
            filepath = os.path.join("static", file.filename)
            file.save(filepath)
            text_input = extract_text_from_image(filepath)
        else:
            text_input = user_input

        # 多 Agent 协作
        intent = detect_intent(text_input)
        escalation = check_escalation(intent)
        if escalation:
            response = "复杂问题，已推送人工客服处理。"
            status = "escalated"
        else:
            response = generate_answer(text_input)
            status = "handled_by_ai"

        # 处理时间
        end_time = datetime.now()
        processing_time = (end_time - start_time).total_seconds()

        # 存入数据库
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO tickets (user_input, input_type, intent, response, status, processed_at, escalation_flag, processing_time)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (text_input, input_type, intent, response, status, end_time, int(escalation), processing_time))
        conn.commit()
        conn.close()

    history = get_recent_history()
    return render_template("index.html", response=response, history=history)

if __name__ == "__main__":
    os.makedirs("database", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    app.run(debug=True)