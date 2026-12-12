import sqlite3
from contextlib import closing


def category_counts(tickets):
    """Count tickets by category, breaking count ties alphabetically."""
    with closing(sqlite3.connect(":memory:")) as conn:
        conn.execute("CREATE TABLE tickets (id TEXT, category TEXT)")
        conn.executemany(
            "INSERT INTO tickets (id, category) VALUES (:id, :category)",
            tickets,
        )
        return conn.execute("""
            SELECT category, COUNT(*) AS ticket_count
            FROM tickets
            GROUP BY category
            ORDER BY ticket_count DESC, category ASC
        """).fetchall()


def top_category(tickets):
    """Return the category with the most tickets, or None for no tickets."""
    counts = category_counts(tickets)
    return counts[0][0] if counts else None
