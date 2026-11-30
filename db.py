"""Data access for Hospital DB."""

import sqlite3
from sqlite3 import IntegrityError

_connection = sqlite3.connect("hospital.db")
_connection.execute("PRAGMA foreign_keys = ON")

_connection.execute("""
CREATE TABLE IF NOT EXISTS patients(
    amka TEXT PRIMARY KEY,
    onoma TEXT NOT NULL,
    epitheto TEXT NOT NULL,
    imerominia_gennisis TEXT NOT NULL,
    filo TEXT NOT NULL,
    tipos_aimotos TEXT,
    arithmos_tilefwnou TEXT NOT NULL,
    email TEXT,
    diefthinsi TEXT,
    is_active INTEGER NOT NULL
)
""")

_connection.execute("""
CREATE TABLE IF NOT EXISTS doctors(
    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    onoma TEXT NOT NULL,
    epitheto TEXT NOT NULL,
    eidikotita TEXT NOT NULL,
    arithmos_tilefwnou TEXT NOT NULL,
    email TEXT
)
""")

_connection.execute("""
CREATE TABLE IF NOT EXISTS appointments(
    appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_amka TEXT NOT NULL,
    doctor_id INTEGER NOT NULL,
    imerominia_episkepsis TEXT NOT NULL,
    aitia TEXT NOT NULL,
    is_active INTEGER NOT NULL,
    FOREIGN KEY (patient_amka) REFERENCES patients (amka) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors (doctor_id)
)
""")

_connection.commit()

def add_new_patient(amka, onoma, epitheto, imerominia_gennisis, filo, tipos_aimotos, arithmos_tilefwnou, email, diefthinsi, is_active):
    with _connection:
        _connection.execute(
            "INSERT INTO patients VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (amka, onoma, epitheto, imerominia_gennisis, filo, tipos_aimotos, arithmos_tilefwnou, email, diefthinsi, is_active),
        )

def add_new_doctor(onoma, epitheto, eidikotita, arithmos_tilefwnou, email):
    with _connection:
        _connection.execute(
            "INSERT INTO doctors (onoma, epitheto, eidikotita, arithmos_tilefwnou, email) VALUES (?, ?, ?, ?, ?)",
            (onoma, epitheto, eidikotita, arithmos_tilefwnou, email),
        )

def add_new_appointment(patient_amka, doctor_id, imerominia_episkepsis, aitia, is_active):
    with _connection:
        _connection.execute(
            "INSERT INTO appointments (patient_amka, doctor_id, imerominia_episkepsis, aitia, is_active) VALUES (?, ?, ?, ?, ?)",
            (patient_amka, doctor_id, imerominia_episkepsis, aitia, is_active),
        )


def get_records(table):
    if table not in ("patients", "doctors", "appointments"):
        raise ValueError(f"Unknown record type: {table}")
    return _connection.execute(f"SELECT * FROM {table}").fetchall()


def close():
    _connection.close()
