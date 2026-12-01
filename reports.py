# reports.py
# Reports that use a JOIN (tasks with their checklist name)
# and aggregate functions (COUNT, SUM, AVG) to summarize each checklist.
from database import get_connection


def task_report():
    """JOIN the tasks and checklists tables. Each row is (checklist name, description, priority, is_done)."""
    connection = get_connection()
    rows = connection.execute(
        """
        SELECT c.name, t.description, t.priority, t.is_done
        FROM tasks AS t
        JOIN checklists AS c ON t.checklist_id = c.id
        ORDER BY c.name, t.id
        """
    ).fetchall()
    connection.close()
    return rows


def summary_report():
    """For each checklist, count the tasks, count the done tasks, and find the percent done.
    Each row is (checklist name, total tasks, done tasks, percent done).
    LEFT JOIN keeps checklists that have no tasks yet."""
    connection = get_connection()
    rows = connection.execute(
        """
        SELECT c.name,
               COUNT(t.id) AS total_tasks,
               COALESCE(SUM(t.is_done), 0) AS done_tasks,
               ROUND(COALESCE(AVG(t.is_done) * 100, 0)) AS percent_done
        FROM checklists AS c
        LEFT JOIN tasks AS t ON t.checklist_id = c.id
        GROUP BY c.id
        ORDER BY c.name
        """
    ).fetchall()
    connection.close()
    return rows


def print_task_report():
    """Print the JOIN report in a readable table."""
    rows = task_report()
    print("\n=== All tasks ===")
    if not rows:
        print("No tasks yet.")
        return
    for name, description, priority, is_done in rows:
        mark = "[x]" if is_done else "[ ]"
        print(f"{name:<20} {mark} {description} ({priority})")


def print_summary_report():
    """Print the summary report (COUNT, SUM, AVG) in a readable table."""
    rows = summary_report()
    print("\n=== Summary ===")
    if not rows:
        print("No checklists yet.")
        return
    for name, total, done, percent in rows:
        print(f"{name:<20} {done}/{total} done ({int(percent)}%)")


# This part runs only when I start this file directly, as a quick test
if __name__ == "__main__":
    print_task_report()
    print_summary_report()