from flask import Blueprint, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

main = Blueprint("main", __name__)


def get_connection():
    connection = sqlite3.connect("prospects.db")
    connection.row_factory = sqlite3.Row
    return connection


def get_prospects():
    connection = get_connection()
    cursor = connection.cursor()
    # Sort: alive prospects (is_dead = 0) first, then dead ones at the bottom.
    # Within each group, newest filings first.
    cursor.execute("""
        SELECT * FROM prospects
        ORDER BY is_dead ASC, filed_date DESC
    """)
    rows = cursor.fetchall()
    connection.close()
    return rows


@main.route("/")
def home():
    prospects = get_prospects()
    return render_template("index.html", prospects=prospects)


@main.route("/add_note/<int:prospect_id>", methods=["POST"])
def add_note(prospect_id):
    new_note = request.form.get("new_note", "").strip()

    if not new_note:
        return redirect(url_for("main.home"))

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT notes FROM prospects WHERE id = ?", (prospect_id,))
    row = cursor.fetchone()
    existing_notes = row["notes"] if row else ""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    new_entry = f"{timestamp} - {new_note}"

    if existing_notes:
        updated_notes = new_entry + "\n" + existing_notes
    else:
        updated_notes = new_entry

    cursor.execute(
        "UPDATE prospects SET notes = ? WHERE id = ?",
        (updated_notes, prospect_id)
    )
    connection.commit()
    connection.close()

    return redirect(url_for("main.home"))


@main.route("/toggle_dead/<int:prospect_id>", methods=["POST"])
def toggle_dead(prospect_id):
    connection = get_connection()
    cursor = connection.cursor()

    # Flip is_dead: if it's 0, make it 1. If it's 1, make it 0.
    cursor.execute(
        "UPDATE prospects SET is_dead = 1 - is_dead WHERE id = ?",
        (prospect_id,)
    )
    connection.commit()
    connection.close()

    return redirect(url_for("main.home"))