"""CodeQuest: a beginner-friendly command-line learning tracker."""
import json
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read tasks.json. Starting with an empty list.")
        return []


def save_tasks(tasks):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4, ensure_ascii=False)


def add_task(tasks):
    title = input("What do you want to learn or build? ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    category = input("Category (Python / AI-ML / Web / Other): ").strip() or "Other"
    task_id = max((t.get("id", 0) for t in tasks), default=0) + 1
    tasks.append({
        "id": task_id,
        "title": title,
        "category": category,
        "created": date.today().isoformat(),
        "completed": False
    })
    save_tasks(tasks)
    print(f"Added task #{task_id}.")


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet. Add your first learning goal!")
        return
    print("\nYOUR LEARNING TASKS")
    print("-" * 68)
    for task in tasks:
        status = "DONE" if task.get("completed") else "TODO"
        print(f"#{task['id']:<3} [{status:<4}] {task['title']} | {task['category']}")
    print("-" * 68)


def complete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("Enter the task ID to mark complete: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    for task in tasks:
        if task.get("id") == task_id:
            if task.get("completed"):
                print("That task is already completed.")
            else:
                task["completed"] = True
                save_tasks(tasks)
                print("Nice work! Task marked complete.")
            return
    print("Task ID not found.")


def show_stats(tasks):
    total = len(tasks)
    completed = sum(bool(t.get("completed")) for t in tasks)
    pending = total - completed
    percent = completed / total * 100 if total else 0
    print("\nYOUR PROGRESS")
    print(f"Total tasks     : {total}")
    print(f"Completed       : {completed}")
    print(f"Still learning  : {pending}")
    print(f"Completion rate : {percent:.1f}%")


def main():
    tasks = load_tasks()
    while True:
        print("\n" + "=" * 34)
        print("          CODEQUEST")
        print("     Learn • Build • Improve")
        print("=" * 34)
        print("1. Add a learning task")
        print("2. View all tasks")
        print("3. Mark a task complete")
        print("4. View progress")
        print("5. Exit")
        choice = input("\nChoose an option (1-5): ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            show_stats(tasks)
        elif choice == "5":
            print("Keep learning. Keep building. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
