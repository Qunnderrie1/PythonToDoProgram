class ToDo:
    def __init__(self, task_id , text, is_completed ):
        self.task_id = task_id
        self.text = text
        self.is_completed = is_completed
    def complete_task(self):
        if self.isCompleted == True:
            self.isCompleted = True
        else:
            self.isCompleted = False
    def display_task(self):
        print(f"Task ID: {self.task_id}")
        print(f"Task: {self.text}")
        print(f"Is Completed: {self.isCompleted}")

print("================================")
print("======== ToDo Application ======")
print("================================")
print("")
task_id_count = 0
keep_going = True
user_tasks = []
task_completion = False

# Get user name
user_name = input("Enter your name: ")
#Greet user
print(f"Hello, {user_name}!")

while keep_going:
    task_id_count = task_id_count + 1;
    user_input = input("Would you like to create a task? y or n: ")
    if user_input == 'y':
         user_text = input("Enter new task: ")
         user_action = input("Is task completed? y or n:  ")
         if user_action == 'y':
             task_completion = True
         else:
             task_completion = False
         user_tasks.append(ToDo(task_id_count, user_text, task_completion))
    else:
        keep_going = False
        print("")
        for todos in user_tasks:
            print(f"Task Id: {todos.task_id}")
            print(f"Task: {todos.text}")
            print(f"Completed?: {todos.is_completed}")
            print("")
        print("")
        print(f"Thanks for using this program! {user_name}")






