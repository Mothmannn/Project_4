tasks = []

print(''' 
    Welcome to the To-Do List Application! 
    Menu:
      - Add Tasks
      - View Tasks
      - Delete Tasks
      - Edit Tasks
      - Exit

''')

def pick_option():
    try:
        option = input("Please select an option: ").strip().lower()
        while option not in ['add tasks', 'view tasks', 'delete tasks', 'edit tasks', 'exit']:
            option = input(''' 
Invalid option selected. 
Please select a valid option: ''').strip().lower()
    except ValueError as ve:
        print(ve)
        option = ''
    finally:
        return option


def operate_tasks(option):
    while option != 'exit':
        if option == 'add tasks':
            task = input("Enter the task you want to add: ").strip()
            tasks.append(task)
            print(f'Task "{task}" added successfully!')
            option = input("\nPlease select an option: ").strip().lower()

        if option == 'view tasks':
            if not tasks:
                print("No tasks in the list.")
                option = input("\nPlease select an option: ").strip().lower()
            else:
                print("Your Tasks:")
                for idx, task in enumerate(tasks, start=1):
                    print(f"{idx}. {task}")
                option = input("\nPlease select an option: ").strip().lower()

        if option == 'edit tasks':
            if not tasks:
                print("No tasks to edit.")
                option = input("\nPlease select an option: ").strip().lower()
            else:
                print('''
Your Tasks:''')
                for idx, task in enumerate(tasks, start=1):
                    print(f"{idx}. {task}")
                try:
                    task_num = int(input("Enter the task number to edit: "))
                    if 1 <= task_num <= len(tasks):
                        new_task = input("Enter the new task description: ").strip()
                        tasks[task_num - 1] = new_task
                        print(f'Task number {task_num} updated successfully!')
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")
                finally:
                    option = input("\nPlease select an option: ").strip().lower()

        if option == 'delete tasks':
            if not tasks:
                print("No tasks to delete.")
                option = input("\nPlease select an option: ").strip().lower()
            else:
                print('''
Your Tasks:''')
                for idx, task in enumerate(tasks, start=1):
                    print(f"{idx}. {task}")
                try:
                    task_num = int(input("Enter the task number to delete: "))
                    if 1 <= task_num <= len(tasks):
                        removed_task = tasks.pop(task_num - 1)
                        print(f'Task "{removed_task}" deleted successfully!')
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")
                finally:
                    option = input("\nPlease select an option: ").strip().lower()


option = pick_option()
operate_tasks(option)