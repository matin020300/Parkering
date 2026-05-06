from flask import Flask, render_template
import mariadb

app = Flask(__name__)

def get_conn():
    return mariadb.connect(
        user="matin",
        password="mypassword",
        host="10.2.3.143",
        port=3306,
        database="your_database_name"  # ⚠️ DATABASE MANGLER
    )

@app.route("/")
def root():
    return render_template("parkering.html")

@app.route("/test")
def test():
    return render_template("test.html")

@app.route("/ping")
def ping():
    try:
        conn = get_conn()
        conn.close()
        return "Db connection works"
    except Exception as e:
        return f"DB connection failed: {e}"

@app.route("/DATABASE") #DATABASE NAVN MANGLER
def visitors():
    try:
        conn = get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM #DATABASE#") #DATABASE NAVN MANGLER
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return str(rows)
    except Exception as e:
        return f"Query failed: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)