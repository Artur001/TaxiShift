CREATE TABLE IF NOT EXISTS drivers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT
);

CREATE TABLE IF NOT EXISTS rides (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ride_date TEXT NOT NULL,
    ride_time TEXT NOT NULL,
    pickup TEXT NOT NULL,
    destination TEXT NOT NULL,
    status TEXT NOT NULL,
    driver_id INTEGER,
    created_at TEXT NOT NULL,
    FOREIGN KEY (driver_id) REFERENCES drivers(id)
);
