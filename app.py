from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# BOOKING PAGE (FORM SUBMIT)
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
        INSERT INTO bookings (name, email, phone, trek, people, days, message)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, email, phone, trek, people, days, message))

    conn.commit()
    conn.close()

    return f"""
    <h1>Booking Confirmed ✅</h1>
    <p>Name: {name}</p>
    <p>Trek: {trek}</p>
    <p>People: {people}</p>
    <p>Days: {days}</p>
    <p>Phone: {phone}</p>
    <p>Email: {email}</p>

    <a href="/">Go Back</a>
    """


# ADMIN PANEL
@app.route("/admin")
def admin():
    conn = sqlite3.connect("bookings.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM bookings")
    data = cursor.fetchall()
    conn.close()

    rows = ""
    for r in data:
        rows += f"""
        <tr>
            <td>{r[0]}</td>
            <td>{r[1]}</td>
            <td>{r[2]}</td>
            <td>{r[3]}</td>
            <td>{r[4]}</td>
            <td>{r[5]}</td>
            <td>{r[6]}</td>
            <td>{r[7]}</td>
        </tr>
        """

    return f"""
    <h1>Admin Panel 📊</h1>
    <h3>Total Bookings: {len(data)}</h3>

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
        {rows}
    </table>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

