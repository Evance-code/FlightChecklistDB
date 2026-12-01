# operations.py
# Functions that add, read, change, and remove data in the database
# (INSERT, SELECT, UPDATE, DELETE).
import sqlite3
from database import get_connection, create_tables


def add_checklist(name):
    """INSERT a new checklist. Returns True if added, False if the name is already used."""
    connection = get_connection()
    try:
        # The ? is a safe placeholder, so typed text can not break the SQL
        connection.execute("INSERT INTO checklists (name) VALUES (?)", (name,))
        connection.commit()
        return True
    except sqlite3.IntegrityError:
        # The name column is UNIQUE, so a duplicate name raises this error
        return False
    finally:
        connection.close()


def get_checklist_id(name):
    """SELECT the id of a checklist by its name. Returns None if it does not exist."""
    connection = get_connection()
    row = connection.execute(
        "SELECT id FROM checklists WHERE name = ?", (name,)
    ).fetchone()
    connection.close()
    return row[0] if row else None


def add_task(checklist_name, description, priority="normal"):
    """INSERT a new task into a checklist. Returns False if the checklist does not exist."""
    checklist_id = get_checklist_id(checklist_name)
    if checklist_id is None:
        return False
    # Only allow the three priorities we use
    if priority not in ("high", "normal", "low"):
        priority = "normal"
    connection = get_connection()
    connection.execute(
        "INSERT INTO tasks (checklist_id, description, priority) VALUES (?, ?, ?)",
        (checklist_id, description, priority),
    )
    connection.commit()
    connection.close()
    return True


def list_checklists():
    """SELECT the names of all checklists, in alphabetical order."""
    connection = get_connection()
    rows = connection.execute("SELECT name FROM checklists ORDER BY name").fetchall()
    connection.close()
    return [row[0] for row in rows]


def list_tasks(checklist_name):
    """SELECT the tasks of one checklist. Each task is (id, description, priority, is_done)."""
    checklist_id = get_checklist_id(checklist_name)
    if checklist_id is None:
        return []
    connection = get_connection()
    rows = connection.execute(
        "SELECT id, description, priority, is_done FROM tasks WHERE checklist_id = ? ORDER BY id",
        (checklist_id,),
    ).fetchall()
    connection.close()
    return rows


def mark_done(task_id):
    """UPDATE a task to done. Returns True if a task was changed."""
    connection = get_connection()
    cursor = connection.execute("UPDATE tasks SET is_done = 1 WHERE id = ?", (task_id,))
    connection.commit()
    changed = cursor.rowcount > 0
    connection.close()
    return changed


def change_priority(task_id, priority):
    """UPDATE the priority of a task. Returns True if a task was changed."""
    if priority not in ("high", "normal", "low"):
        return False
    connection = get_connection()
    cursor = connection.execute(
        "UPDATE tasks SET priority = ? WHERE id = ?", (priority, task_id)
    )
    connection.commit()
    changed = cursor.rowcount > 0
    connection.close()
    return changed


def delete_task(task_id):
    """DELETE one task. Returns True if a task was removed."""
    connection = get_connection()
    cursor = connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    connection.commit()
    removed = cursor.rowcount > 0
    connection.close()
    return removed


def delete_checklist(name):
    """DELETE a checklist. Its tasks are removed too (ON DELETE CASCADE)."""
    connection = get_connection()
    cursor = connection.execute("DELETE FROM checklists WHERE name = ?", (name,))
    connection.commit()
    removed = cursor.rowcount > 0
    connection.close()
    return removed


# This part runs only when I start this file directly, as a quick test
if __name__ == "__main__":
    create_tables()
    delete_checklist("Test list")  # start clean if an old test is left over
    add_checklist("Test list")
    add_task("Test list", "Check fuel", "high")
    add_task("Test list", "Cleaning")
    tasks = list_tasks("Test list")
    print(tasks)
    first_id = tasks[0][0]
    mark_done(first_id)
    change_priority(tasks[1][0], "low")
    print(list_tasks("Test list"))
    delete_task(first_id)
    print(list_tasks("Test list"))
    delete_checklist("Test list")
    print(list_checklists())