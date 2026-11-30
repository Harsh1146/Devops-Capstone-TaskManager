import sqlite3
from flask import Flask, request, jsonify, render_template_string, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "simple-devops-secret"
DB_NAME = "notes.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Simple DevOps Notes</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: flex-start;
            padding: 50px 16px;
            color: #1e293b;
        }
        .container {
            background: #ffffff;
            width: 100%;
            max-width: 640px;
            padding: 32px;
            border-radius: 14px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.25);
        }
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 2px solid #f1f5f9;
            padding-bottom: 16px;
            margin-bottom: 24px;
        }
        .header h2 {
            font-size: 22px;
            color: #0f172a;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .badge {
            background: #dbeafe;
            color: #1d4ed8;
            font-size: 12px;
            font-weight: 600;
            padding: 4px 10px;
            border-radius: 999px;
        }
        .logout-btn {
            text-decoration: none;
            color: #64748b;
            font-size: 14px;
            font-weight: 600;
            padding: 6px 12px;
            border: 1px solid #cbd5e1;
            border-radius: 6px;
            transition: all 0.2s;
        }
        .logout-btn:hover {
            background: #f8fafc;
            color: #0f172a;
        }
        .form-group {
            margin-bottom: 14px;
        }
        input, textarea {
            width: 100%;
            padding: 12px 14px;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            font-size: 14px;
            font-family: inherit;
            transition: border-color 0.2s, box-shadow 0.2s;
        }
        input:focus, textarea:focus {
            outline: none;
            border-color: #2563eb;
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
        }
        textarea {
            resize: vertical;
            min-height: 90px;
        }
        .btn-primary {
            background: #2563eb;
            color: #ffffff;
            border: none;
            padding: 12px 20px;
            font-size: 14px;
            font-weight: 600;
            border-radius: 8px;
            cursor: pointer;
            width: 100%;
            transition: background 0.2s;
        }
        .btn-primary:hover {
            background: #1d4ed8;
        }
        .notes-list {
            margin-top: 28px;
            display: flex;
            flex-direction: column;
            gap: 12px;
        }
        .note-card {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-left: 4px solid #2563eb;
            border-radius: 8px;
            padding: 14px 16px;
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            gap: 16px;
        }
        .note-title {
            font-weight: 700;
            font-size: 16px;
            color: #0f172a;
            margin-bottom: 4px;
        }
        .note-content {
            font-size: 14px;
            color: #475569;
            line-height: 1.5;
            white-space: pre-wrap;
        }
        .btn-delete {
            background: #fee2e2;
            color: #dc2626;
            border: none;
            padding: 6px 12px;
            border-radius: 6px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s;
        }
        .btn-delete:hover {
            background: #fecaca;
        }
        .empty-state {
            text-align: center;
            color: #94a3b8;
            font-size: 14px;
            padding: 24px 0;
        }
        .login-subtitle {
            color: #64748b;
            font-size: 14px;
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
<div class="container">
    {% if not session.get('user') %}
        <div class="header">
            <h2>DevOps Notes <span class="badge">ENSP461</span></h2>
        </div>
        <p class="login-subtitle">Sign in to manage your cloud-native deployment notes.</p>
        <form method="POST" action="/login">
            <div class="form-group">
                <input type="text" name="username" placeholder="Username (admin)" required>
            </div>
            <div class="form-group">
                <input type="password" name="password" placeholder="Password (1234)" required>
            </div>
            <button type="submit" class="btn-primary">Sign In</button>
        </form>
    {% else %}
        <div class="header">
            <h2>My Notes <span class="badge">{{ session['user'] }}</span></h2>
            <a href="/logout" class="logout-btn">Logout</a>
        </div>
        <form method="POST" action="/add">
            <div class="form-group">
                <input type="text" name="title" placeholder="Note Title (e.g., Kubernetes Rollout)" required>
            </div>
            <div class="form-group">
                <textarea name="content" placeholder="Write your note details here..." required></textarea>
            </div>
            <button type="submit" class="btn-primary">+ Add Note</button>
        </form>

        <div class="notes-list">
            {% if notes %}
                {% for note in notes %}
                    <div class="note-card">
                        <div>
                            <div class="note-title">{{ note[1] }}</div>
                            <div class="note-content">{{ note[2] }}</div>
                        </div>
                        <a href="/delete/{{ note[0] }}">
                            <button type="button" class="btn-delete">Delete</button>
                        </a>
                    </div>
                {% endfor %}
            {% else %}
                <div class="empty-state">No notes yet. Add your first note above!</div>
            {% endif %}
        </div>
    {% endif %}
</div>
</body>
</html>
"""


@app.route("/")
def home():
    init_db()
    conn = sqlite3.connect(DB_NAME)
    notes = conn.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    conn.close()
    return render_template_string(HTML_PAGE, notes=notes)


@app.route("/login", methods=["POST"])
def login():
    if request.form["username"] == "admin" and request.form["password"] == "1234":
        session["user"] = "admin"
    return redirect(url_for("home"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/add", methods=["POST"])
def add_note():
    if session.get("user"):
        conn = sqlite3.connect(DB_NAME)
        conn.execute(
            "INSERT INTO notes (title, content) VALUES (?, ?)",
            (request.form["title"], request.form["content"]),
        )
        conn.commit()
        conn.close()
    return redirect(url_for("home"))


@app.route("/delete/<int:note_id>")
def delete_note(note_id):
    if session.get("user"):
        conn = sqlite3.connect(DB_NAME)
        conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        conn.commit()
        conn.close()
    return redirect(url_for("home"))


@app.route("/health")
def health():
    return jsonify({"status": "UP"}), 200


@app.route("/api/notes", methods=["GET"])
def api_notes():
    init_db()
    conn = sqlite3.connect(DB_NAME)
    rows = conn.execute("SELECT id, title, content FROM notes").fetchall()
    conn.close()
    return jsonify([{"id": r[0], "title": r[1], "content": r[2]} for r in rows])


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5001, debug=True)