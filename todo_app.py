# ── Task 1: To-Do List ──────────────────────────────────
# Goal    : Users can add tasks and view them
# Key Skill: Lists (append & print loops)

tasks = []   # Empty list to store all tasks

print("=" * 40)
print("       Welcome to To-Do List App")
print("=" * 40)

while True:
    print("\nWhat do you want to do?")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Exit")

    choice = input("\nEnter your choice (1/2/3): ")

    # ── Add a task ──────────────────────────
    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)          # append adds item to list
        print(f"✓ Task added: '{task}'")

    # ── View all tasks ──────────────────────
    elif choice == "2":
        if len(tasks) == 0:
            print("Your to-do list is empty! Add some tasks.")
        else:
            print("\n--- Your To-Do List ---")
            for i, task in enumerate(tasks, start=1):   # print loop
                print(f"{i}. {task}")
            print("-----------------------")

    # ── Exit ────────────────────────────────
    elif choice == "3":
        print("\nGoodbye! Stay productive! 👋")
        break

    else:
        print("Invalid choice! Please enter 1, 2, or 3.")