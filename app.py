from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/book", methods=["POST"])
def book():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    trek = request.form["trek"]
    people = request.form["people"]
    days = request.form["days"]
    message = request.form["message"]

    conn = sqlite3.connect("bookings.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO bookings
    (name, email, phone, trek, people, days, message)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, email, phone, trek, people, days, message))

    conn.commit()
    conn.close()

    return f"""
    <h1>Booking Received ✅</h1>
    <p>Thank you, {name}!</p>
    <p>Trek: {trek}</p>
    <p>People: {people}</p>
    <p>Days: {days}</p>
    <p>Phone: {phone}</p>
    <p>Email: {email}</p>
    <p>Message: {message}</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
 @app.route("/admin")
def admin():
    conn = sqlite3.connect("bookings.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM bookings")
    data = cursor.fetchall()

    conn.close()

    return f"""
    <h1>Admin Panel 📊</h1>
    <table border="1" cellpadding="10">
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Email</th>
            <th>Phone</th>
            <th>Trek</th>
            <th>People</th>
            <th>Days</th>
            <th>Message</th>
        </tr>
        {''.join([f'''
        <tr>
            <td>{row[0]}</td>
            <td>{row[1]}</td>
            <td>{row[2]}</td>
            <td>{row[3]}</td>
            <td>{row[4]}</td>
            <td>{row[5]}</td>
            <td>{row[6]}</td>
            <td>{row[7]}</td>
        </tr>
        ''' for row in data])}
    </table>
    """
