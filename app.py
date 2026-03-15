import sqlite3
from flask import Flask, render_template, request, redirect, url_for
from helpers import valid_date, valid_time, now

app = Flask(__name__)
DB = "taxi.db"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    db = get_db()
    with open("schema.sql") as f:
        db.executescript(f.read())
    db.commit()
    db.close()


init_db()


@app.route("/")
def index():
    db = get_db()

    rides = db.execute("""
        SELECT rides.*, drivers.name AS driver_name
        FROM rides
        LEFT JOIN drivers ON rides.driver_id = drivers.id
        ORDER BY ride_date DESC, ride_time DESC
    """).fetchall()

    db.close()

    return render_template("index.html", rides=rides)


@app.route("/drivers", methods=["GET", "POST"])
def drivers():

    db = get_db()

    if request.method == "POST":

        name = request.form.get("name")
        phone = request.form.get("phone")

        if name:
            db.execute(
                "INSERT INTO drivers (name, phone) VALUES (?, ?)",
                (name, phone)
            )
            db.commit()

    drivers = db.execute(
        "SELECT * FROM drivers ORDER BY name"
    ).fetchall()

    db.close()

    return render_template("drivers.html", drivers=drivers)


@app.route("/rides/new", methods=["GET", "POST"])
def new_ride():

    db = get_db()

    drivers = db.execute(
        "SELECT * FROM drivers"
    ).fetchall()

    if request.method == "POST":

        date = request.form.get("ride_date")
        time = request.form.get("ride_time")
        pickup = request.form.get("pickup")
        destination = request.form.get("destination")
        driver_id = request.form.get("driver_id")

        if valid_date(date) and valid_time(time):

            db.execute(
                """INSERT INTO rides
                (ride_date, ride_time, pickup, destination, driver_id, status, created_at)
                VALUES (?, ?, ?, ?, ?, 'planned', ?)""",
                (date, time, pickup, destination, driver_id, now())
            )

            db.commit()

            db.close()

            return redirect(url_for("index"))

    db.close()

    return render_template("new_ride.html", drivers=drivers)


@app.route("/rides/<int:id>/edit", methods=["GET", "POST"])
def edit_ride(id):

    db = get_db()

    ride = db.execute(
        "SELECT * FROM rides WHERE id = ?",
        (id,)
    ).fetchone()

    drivers = db.execute(
        "SELECT * FROM drivers"
    ).fetchall()

    if request.method == "POST":

        status = request.form.get("status")
        driver = request.form.get("driver_id")

        db.execute(
            "UPDATE rides SET status = ?, driver_id = ? WHERE id = ?",
            (status, driver, id)
        )

        db.commit()

        db.close()

        return redirect(url_for("index"))

    db.close()

    return render_template("edit_ride.html", ride=ride, drivers=drivers)


@app.route("/rides/<int:id>/delete", methods=["POST"])
def delete_ride(id):

    db = get_db()

    db.execute(
        "DELETE FROM rides WHERE id = ?",
        (id,)
    )

    db.commit()

    db.close()

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
