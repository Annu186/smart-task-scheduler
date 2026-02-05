import heapq

task_queue = []

def add_task():
    task_name = input("Enter task name: ")
    priority = int(input("Enter priority (1 = High, 2 = Medium, 3 = Low): "))
    heapq.heappush(task_queue, (priority, task_name))
    print("✅ Task added successfully!\n")

def view_tasks():
    if not task_queue:
        print("⚠ No tasks available.\n")
        return

    print("\nCurrent Tasks (by priority):")
    for priority, task in sorted(task_queue):
        print(f"Task: {task} | Priority: {priority}")
    print()

def execute_task():
    if not task_queue:
        print("⚠ No tasks to execute.\n")
        return

    priority, task = heapq.heappop(task_queue)
    print(f"🚀 Executing task: {task} (Priority: {priority})\n")

def main():
    while True:
        print("====== Smart Task Scheduler ======")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Execute Highest Priority Task")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            execute_task()
        elif choice == "4":
            print("👋 Exiting Task Scheduler. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
