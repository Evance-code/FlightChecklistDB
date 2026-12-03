# Overview

As a software engineer, I want to understand how programs store and use data, because almost every real application depends on a database. This project helped me practice writing code that talks to a relational database with SQL.

FlightChecklistDB is a Python console program that stores flight checklists in a SQLite database. To use it, run `python main.py` and choose an option from the menu. The user can create a checklist (for example, Pre-departure or Turnaround), add tasks with a priority, mark tasks as done, change a task's priority, delete tasks or whole checklists, and view two reports. The program builds each SQL command from what the user types, sends it to the database, reads the results back, and shows them in a clear format.

My purpose in writing this software was to learn how to create a database, and how to insert, update, delete, and query data from my own code. I also wanted to practice joins and aggregate functions, which are used in real reports.

[Software Demo Video](http://youtube.link.goes.here)

# Relational Database

I used SQLite, a small relational database that stores everything in one file (`flight_checklists.db`). Python includes SQLite through the built-in `sqlite3` library, so nothing extra has to be installed. The database file is created automatically the first time the program runs.

The database has two related tables:

* **checklists**: `id` (primary key), `name` (text, unique)
* **tasks**: `id` (primary key), `checklist_id` (foreign key to checklists), `description`, `priority` (high, normal, or low), `is_done` (0 or 1)

Each task belongs to one checklist. When a checklist is deleted, its tasks are deleted too (`ON DELETE CASCADE`).

The program uses these SQL features:

* `INSERT`, `UPDATE`, `DELETE`, and `SELECT` to add, change, remove, and read data
* A `JOIN` of the tasks and checklists tables, so each task is shown with its checklist name
* A `LEFT JOIN` with `GROUP BY` and the aggregate functions `COUNT`, `SUM`, and `AVG` to show how many tasks each checklist has and the percentage that are done

# Development Environment

I used Visual Studio Code to write and run the program, Git to track the code, and GitHub to publish it.

The program is written in Python 3. It uses only the standard library: `sqlite3` for the database, with no other packages to install.

# Useful Websites

* [Python sqlite3 Documentation](https://docs.python.org/3/library/sqlite3.html)
* [SQLite Documentation](https://www.sqlite.org/docs.html)
* [SQLite Tutorial](https://www.sqlitetutorial.net/)
* [Wikipedia: Relational Database](https://en.wikipedia.org/wiki/Relational_database)
* [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL)

# Future Work

* Add a due date to each task, and a report that shows tasks due in a date range.
* Add a menu option to rename a checklist or edit a task description.
* Add a menu option to reset all tasks in a checklist so it can be reused for the next flight.
* Build a simple graphical or web interface on top of the same database.