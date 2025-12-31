import sys
from services import TodoService

def main():
    service = TodoService()

    while True:
        print("\n--- Phase I Todo Console ---")
        print("1. Add Task")
        print("2. View List")
        print("3. Update Task")
        print("4. Mark Complete/Incomplete")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("\nSelect an option: ")

        try:
            if choice == "1":
                title = input("Enter title: ").strip()
                if not title:
                    print("\n[!] Error: Title cannot be empty.")
                    continue
                desc = input("Enter description (optional): ").strip()
                task = service.add_task(title, desc)
                print(f"\n[OK] Task added with ID: {task.id}")

            elif choice == "2":
                tasks = service.list_tasks()
                if not tasks:
                    print("\n[!] No tasks found.")
                else:
                    print("\n--- Task List ---")
                    for t in tasks:
                        status = "[x]" if t.is_completed else "[ ]"
                        print(f"{t.id}. {status} {t.title}")
                        if t.description:
                            print(f"   > {t.description}")

            elif choice == "3":
                task_id = int(input("Enter task ID to update: "))
                title = input("Enter new title (blank to keep current): ")
                desc = input("Enter new description (blank to keep current): ")
                service.update_task(
                    task_id,
                    title=title if title else None,
                    description=desc if desc else None
                )
                print(f"\n[OK] Task {task_id} updated.")

            elif choice == "4":
                task_id = int(input("Enter task ID to toggle: "))
                task = service.toggle_complete(task_id)
                status = "Complete" if task.is_completed else "Incomplete"
                print(f"\n[OK] Task {task_id} marked as {status}.")

            elif choice == "5":
                task_id = int(input("Enter task ID to delete: "))
                service.delete_task(task_id)
                print(f"\n[OK] Task {task_id} deleted.")

            elif choice == "6":
                print("\nExiting. Goodbye!")
                sys.exit(0)
            else:
                print("\n[!] Invalid choice. Please try again.")

        except ValueError as e:
            print(f"\n[ERROR] {e}")
        except Exception as e:
            print(f"\n[FATAL] An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
