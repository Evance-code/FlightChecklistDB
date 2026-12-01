# main.py
# FlightChecklistDB: a text menu for managing flight checklists in a SQLite database.
from database import create_tables
from operations import (
    add_checklist, add_task, list_checklists, list_tasks,
    mark_done, change_priority, delete_task, delete_checklist,
)
from reports import print_task_report, print_summary_report


def ask(prompt):
    """Show a prompt and return what the user typed, without extra spaces."""
    return input(prompt).strip()


def ask_number(prompt):
    """Ask for a whole number. Returns None if the user did not type one."""
    text = ask(prompt)
    if text.isdigit():
        return int(text)
    print("Please enter a number.")
    return None


def choose_checklist():
    """Show the checklists and ask the user to type one name. Returns None if there is none."""
    names = list_checklists()
    if not names:
        print("There are no checklists yet. Create one first (option 1).")
        return None
    print("Checklists:", ", ".join(names))
    name = ask("Checklist name: ")
    if name not in names:
        print("There is no checklist with that name.")
        return None
    return name


def show_tasks(name):
    """Print the tasks of one checklist with their ids."""
    tasks = list_tasks(name)
    print(f"\n--- {name} ---")
    if not tasks:
        print("No tasks yet.")
        return
    for task_id, description, priority, is_done in tasks:
        mark = "[x]" if is_done else "[ ]"
        print(f"{task_id}. {mark} {description} ({priority})")


def print_menu():
    """Print the menu options."""
    print("\n=== Flight Checklist DB ===")
    print("1. Create a checklist")
    print("2. Add a task")
    print("3. Show the tasks of a checklist")
    print("4. Mark a task as done")
    print("5. Change a task's priority")
    print("6. Delete a task")
    print("7. Delete a checklist")
    print("8. Report: all tasks (JOIN)")
    print("9. Report: summary (COUNT, SUM, AVG)")
    print("0. Quit")


def main():
    """Make sure the tables exist, then keep showing the menu until the user quits."""
    create_tables()
    running = True
    while running:
        print_menu()
        choice = ask("Choose an option: ")

        if choice == "1":
            name = ask("Name of the new checklist: ")
            if not name:
                print("The name cannot be empty.")
            elif add_checklist(name):
                print(f'Created "{name}".')
            else:
                print("A checklist with that name already exists.")

        elif choice == "2":
            name = choose_checklist()
            if name:
                description = ask("Task description: ")
                if not description:
                    print("The description cannot be empty.")
                else:
                    priority = ask("Priority (high, normal, low) [normal]: ").lower()
                    add_task(name, description, priority)
                    print("Task added.")

        elif choice == "3":
            name = choose_checklist()
            if name:
                show_tasks(name)

        elif choice == "4":
            name = choose_checklist()
            if name:
                show_tasks(name)
                task_id = ask_number("Id of the task to mark as done: ")
                if task_id is not None:
                    print("Task marked as done." if mark_done(task_id) else "There is no task with that id.")

        elif choice == "5":
            name = choose_checklist()
            if name:
                show_tasks(name)
                task_id = ask_number("Id of the task: ")
                if task_id is not None:
                    priority = ask("New priority (high, normal, low): ").lower()
                    if change_priority(task_id, priority):
                        print("Priority changed.")
                    else:
                        print("Could not change it. Check the id and the priority.")

        elif choice == "6":
            name = choose_checklist()
            if name:
                show_tasks(name)
                task_id = ask_number("Id of the task to delete: ")
                if task_id is not None:
                    print("Task deleted." if delete_task(task_id) else "There is no task with that id.")

        elif choice == "7":
            name = choose_checklist()
            if name:
                print("Checklist deleted." if delete_checklist(name) else "Could not delete it.")

        elif choice == "8":
            print_task_report()

        elif choice == "9":
            print_summary_report()

        elif choice == "0":
            running = False

        else:
            print("That is not a valid option.")

    print("Goodbye!")


# Start the program only when this file is run directly
if __name__ == "__main__":
    main()