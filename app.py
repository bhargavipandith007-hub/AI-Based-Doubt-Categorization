from flask import Flask, render_template, request, redirect
import csv

app = Flask(__name__)

CSV_FILE = "doubts.csv"

# 🔹 Categorization
def categorize(text):
    text = text.lower()

    if "dbms" in text or "sql" in text:
        return "DBMS"
    elif "os" in text or "process" in text:
        return "Operating Systems"
    elif "java" in text:
        return "Java"
    else:
        return "General"


# 🎓 Student Dashboard
@app.route("/")
def index():
    doubts = []

    try:
        with open(CSV_FILE, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader, None)

            for row in reader:
                while len(row) < 4:
                    row.append("")
                doubts.append(row)
    except:
        pass

    return render_template("index.html", doubts=doubts)


# 📝 Submit Doubt
@app.route("/submit", methods=["POST"])
def submit():
    question = request.form.get("question")

    if not question:
        return redirect("/")

    category = categorize(question)

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([question, category, "", "Not Viewed"])

    return redirect("/")


# 🔐 Login (Simple Password)
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        password = request.form.get("password")

        if password == "123":
            return redirect("/teacher")
        else:
            return render_template("login.html", error="❌ Wrong password")

    return render_template("login.html")


# 👨‍🏫 Teacher Dashboard
@app.route("/teacher")
def teacher():
    doubts = []

    try:
        with open(CSV_FILE, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader, None)

            for i, row in enumerate(reader, start=1):
                while len(row) < 4:
                    row.append("")
                doubts.append((i, row))
    except:
        pass

    return render_template("teacher.html", doubts=doubts)


# ✏️ Reply to Doubt
@app.route("/reply/<int:id>", methods=["POST"])
def reply(id):
    rows = []

    with open(CSV_FILE, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))

    answer = request.form.get("answer")

    if answer:
        rows[id][2] = answer
        rows[id][3] = "Viewed"

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    return redirect("/teacher")


# 🚀 Run App
if __name__ == "__main__":
    app.run(debug=True)