import sqlite3
from config import DATABASE
import random


def get_connection():
    return sqlite3.connect(DATABASE)


def get_top_100_movies():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT title, vote_average
        FROM movies
        WHERE vote_count > 100
        ORDER BY vote_average DESC
        LIMIT 100
    """)

    movies = cursor.fetchall()
    conn.close()
    return movies


def get_random_movie(min_rating=None):
    conn = get_connection()
    cursor = conn.cursor()

    if min_rating is None:
        cursor.execute("""
            SELECT title, vote_average, overview
            FROM movies
            ORDER BY RANDOM()
            LIMIT 1
        """)
    else:
        cursor.execute("""
            SELECT title, vote_average, overview
            FROM movies
            WHERE vote_average >= ?
            ORDER BY RANDOM()
            LIMIT 1
        """, (min_rating,))

    movie = cursor.fetchone()
    conn.close()
    return movie
