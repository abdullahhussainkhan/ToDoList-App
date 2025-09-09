#ToDo-list(app)
import numpy as np
import glob
from colorama import Fore, Style, init
init(autoreset=True)

USERS_FILE = "users.txt" # file to store user accounts
FEEDBACK_FILE = "feedback.txt"  # file to store user feedback
 
 #function for feedback
def save_feedback(username, feedback):
    with open(FEEDBACK_FILE, "a") as f:
        f.write(f"User: {username}\nFeedback: {feedback}\n{'-'*40}\n")
        print(Fore.GREEN + " Thank you for you feedback. This means a Lot to me!")
#-----------------------------------------------------------------------------------------------------------
# view all feedback(admin only)
def view_feedback():
    try:
        with open(FEEDBACK_FILE, "r") as f:
            print(Fore.YELLOW + "\n📢 All User Feedback:")
            print(Fore.CYAN + f.read())
    except FileNotFoundError:
        print(Fore.CYAN + "📭 No feedback available yet.")
#-----------------------------------------------------------------------------------------------------------
#multiple users' tasks(admin view)
def view_all_users_tasks():
    print(Fore.YELLOW + "\n📂 All Users' Tasks:")
    for file in glob.glob("*_tasks.txt"):
        username = file.replace("_tasks.txt", "")
        tasks = load_tasks(username)
        print(Fore.MAGENTA + f"\n👤 {username}:")
        if len(tasks) == 0:
            print(Fore.CYAN + "  📭 No tasks.")
        else:
            for i, task in enumerate(tasks, 1):
                print(Fore.CYAN + f"  {i}. {task[0]} | Deadline: {task[1]} | Status: {task[2]}")
#-----------------------------------------------------------------------------------------------------------
# function to save user accounts in a file
def load_accounts():
    users = {}
    try:
        with open(USERS_FILE, "r") as f:
            for line in f:
                parts = line.strip().split("|")
                if len(parts) == 4: # username|password|email|password
                    u, p, e, n = parts
                    users[u] = {'password':p, 'email':e, 'phone':n } # add u: username, p:password, e:email, n:phone number to the users dictionary
    except FileNotFoundError:
        print(Fore.CYAN + "⚠️ No user accounts found. Please sign up first.")
        open(USERS_FILE, "a").close() # create the file if it doesn't exist
    return users # return empty dictionary if file not found
#----------------------------------------------------------------------------------------------------------- 
# funtion to save user accounts in a file    
def save_accounts(users):
    with open (USERS_FILE, "w") as f:
        for u, info in users.items():  # u: username, info: {password, email, number}
            f.write(f"{u}|{info['password']}|{info['email']}|{info['phone']}\n")
users = load_accounts()  # {'username', 'password'}
#-----------------------------------------------------------------------------------------------------------                    
# function to save the tasks in a file
def save_tasks(username, todo_list):
    # save the tasks in a file with username
    filename = f"{username}_tasks.txt"
    with open(filename, "w") as f:
        for task, deadline, status in todo_list: # iterate through the todo_list
            f.write(f"{task}|{deadline}|{status}\n")
#-----------------------------------------------------------------------------------------------------------            
# function to load the tasks from a file
def load_tasks(username):
    # load the tasks from a file with username
    filename = f"{username}_tasks.txt"
    tasks = []
    try:
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split("|") # split the line by |
                if len(parts) == 3:
                    tasks.append(parts) # append the task, deadline and status to the tasks list  
    except FileNotFoundError:
        print(Fore.CYAN + "📭 No saved tasks found.")
        return np.empty((0, 3), dtype=object) #no file yet.
    return np.array(tasks, dtype=object) # convert the tasks list to a numpy array
#-----------------------------------------------------------------------------------------------------------  
# function to display the application logo        
def art():
    logo = r"""
-------------------------------------------------------------------------------
                       T O   D O   L I S T   A P P L I C A T I O N
-------------------------------------------------------------------------------
"""
    print(Fore.YELLOW + Style.BRIGHT + logo)

art() #for displaying art
#-----------------------------------------------------------------------------------------------------------
#for loging and signing up
# Function for sign up:
def sign_up():
    print(Fore.YELLOW + Style.BRIGHT + "----------------------")
    print(Fore.MAGENTA + Style.BRIGHT + " Sign Up Here ")
    print(Fore.YELLOW + Style.BRIGHT + "----------------------")
    username = input(Fore.CYAN + "Enter your username: ")
    email_address = input(Fore.CYAN + "Enter your Email Address: ")
    phone_number = input(Fore.CYAN + "Enter your Phone Number: ")
    password = input(Fore.CYAN + "Enter your password: ")
    confirm_password = input(Fore.CYAN + "Enter your confirm password: ")

    #check if username or password is empty
    if username == "" or password == "" or email_address == "" or phone_number == "":
        print(Fore.RED + Style.BRIGHT + "❌ Please fill in the empty space to continue.")
        return False
     #while true loop for checking the conditions for email and phone number
     # for email address
    while True:
        if "@" in email_address and "." in email_address:
            break
        else:
            print(Fore.RED + "⚠️ Invalid email address. Enter a valid email address.")
            email_address = input(Fore.CYAN + "Enter your Email Address: ")
    #validate for phone number
    while True:
        if phone_number.isdigit() and len(phone_number) == 11:
            break
        else:
            print(Fore.RED + "⚠️ Invalid Phone Number. Enter a valid phone number.")
            phone_number = input(Fore.CYAN + "Enter your Phone Number: ")  

    #check if username already exists
    if username in users:
        print(Fore.RED + Style.BRIGHT + "⚠️ Username already exists. Please choose a different one.")
        return False
    if confirm_password != password:
         print(Fore.RED + Style.BRIGHT + "⚠️ Passwords do not match. Please try again.")
         return False
    else:
        users[username] = {
        'password': password,
        'email': email_address,
        'phone': phone_number
     }
        save_accounts(users) # save the accounts to a file.
        print(Fore.GREEN + Style.BRIGHT + "✅ Sign Up successful! 🎉 You can now Login.")
        print(Fore.GREEN + f"Welcome {username}! You can now Login 🔐.")
        return True
#-----------------------------------------------------------------------------------------------------------    
#function for changing the password        
def change_password(users):
    
        print(Fore.YELLOW + Style.BRIGHT + "\n--- 🔐 Change Password ---")
        uname = input(Fore.CYAN +"Enter your Username:")
        email = input(Fore.CYAN + "Enter your registered Email Address: ")
     
        if uname not in users or email != users[uname]['email']:
                print(Fore.RED + "❌ Incorrect Username OR Email Address. Try again.")
                return users 
          
        #ask for new password
        new_password = input(Fore.CYAN + "Enter your new password: ")
        if new_password == "":
           print(Fore.RED + "❌ Password cannot be empty. Please try again.")
           return users
        confirm_password = input(Fore.CYAN + "Enter confirmed password: ")
        if confirm_password == new_password:
            users[uname]['password'] = new_password
            print(Fore.GREEN + "✅ Password updated successfully.")
            save_accounts(users)
            return users
        else:
            print(Fore.RED + "❌ Passwords do not match. Please try again.")  
#-----------------------------------------------------------------------------------------------------------    
# Function for Login
def login():
    print(Fore.YELLOW + Style.BRIGHT + "---------------------")
    print(Fore.MAGENTA + Style.BRIGHT + " Login Here: ")
    print(Fore.YELLOW + Style.BRIGHT + "---------------------")
    username = input(Fore.CYAN + "Enter Your Username: ")
    password = input(Fore.CYAN + "Enter Your Password: ")
    #check if username or password is empty
    if username == "" or password == "":
        print(Fore.RED + "❌ Username and Password cannot be empty. Please try again.")
        return None
    if username in users and users[username]['password'] == password:
        print(Fore.GREEN + f"\nHello 👋, {username}")
        return username
    else:
        print(Fore.RED + Style.BRIGHT + "❌ Incorrect Username or Password. Please try again.")
        return None
#-----------------------------------------------------------------------------------------------------------
# Function for Login System
def login_system():
 while True:
    print(Fore.YELLOW + Style.BRIGHT + "\n--- 📝 Welcome to To-Do List App ---")
    print(Fore.MAGENTA + Style.BRIGHT + "👉 Please choose an option:")
    print(Fore.CYAN + "1️⃣ 🆕 Sign Up")
    print(Fore.CYAN + "2️⃣ 🔐 Login")
    print(Fore.CYAN + "3️⃣ 🔀 Forget Pasword")
    print(Fore.CYAN + "4️⃣ 🚪 Exit")

    choice = input(Fore.MAGENTA + "Enter your choice (1-4): ")

    if choice == "1":
        sign_up()
    elif choice == "2":
        username = login()
        if username:
            main_menu(username)
    elif choice == "3":
        change_password(users)        
    elif choice == "4":
        print(Fore.CYAN + "👋 Exiting the To-Do List Application. Goodbye! 📝")
        print(Fore.CYAN + " Thank you for using the To-Do List Application! ")
        print(Fore.CYAN + " Before you exit, please give you feedback about the app! ")
        feedback = input(Fore.CYAN + "📝 Write your feedback here: ").strip()
        if not feedback:
            print(Fore.RED + "⚠️ Feedback is empty.")
        else:
                # if no one has logged in yet, save as 'Guest'
            save_feedback(locals().get("username", "Guest"), feedback)
            print(Fore.CYAN + "👋 Exiting...")
            # return instead of exit() so tests or packagers don't get killed unexpectedly
        return
    else:
        print(Fore.RED + "⚠️ Invalid Choice. Please try again.")
#-----------------------------------------------------------------------------------------------------------        
# Main loop for the TO-DO List application
def main_menu(username): 
 #load user's tasks from file
 todo_list = load_tasks(username)
 if todo_list is None or todo_list.size == 0:
#empty array for tasks:['tasks','deadline','status']
     todo_list = np.empty((0, 3), dtype=object)  #2D array with 3 columns for task, deadine, and status
#random deadlines
 random_deadlines = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

#main menu loop      
 while True:
    print(Fore.YELLOW + Style.BRIGHT + "\n" + "-" * 50)
    print(Fore.MAGENTA + Style.BRIGHT + " -------- 📋 MAIN MENU -------- ")
    print(Fore.YELLOW + Style.BRIGHT + "-" * 50)
    print(Fore.CYAN + "1️⃣ ➕ Add Task")
    print(Fore.CYAN + "2️⃣ 📄 View All Tasks")
    print(Fore.CYAN + "3️⃣ 🔎 Search Tasks")
    print(Fore.CYAN + "4️⃣ ✏️ Edit Task")
    print(Fore.CYAN + "5️⃣ ❌ Remove Tasks")
    print(Fore.CYAN + "6️⃣ ✅ Mark Task as Completed")
    print(Fore.CYAN + "7️⃣ ⏳ View Pending Tasks")
    print(Fore.CYAN + "8️⃣ 🔀 Filter Tasks")
    print(Fore.CYAN + "9️⃣ 📊 View Task Stats")
    print(Fore.CYAN + "🔟 🎯 Pick a Random Task")
    print(Fore.CYAN + "1️⃣1️⃣ 🔀 Shuffle Task Order")
    print(Fore.CYAN + "1️⃣2️⃣ 🚪 Logout")


    choice = input(Fore.MAGENTA + Style.BRIGHT + "\n⚡ Please select an option (1-12): ")
#-----------------------------------------------------------------------------------------------------------
# 1. Add Task
    if choice == "1":
      task = input(Fore.CYAN + "Enter the task: ")  

    # Check if user left the task empty
      if task == "":
        print(Fore.RED + "⚠️ You must enter a task name. Task not added. ❌")
      else:
        deadline = input(Fore.CYAN + "Enter the deadline (or leave empty for random): ")

        if deadline == "":   #  if user didn’t type deadline, assign random
            deadline = np.random.choice(random_deadlines)
            print(Fore.BLUE + f"Random deadline assigned: {deadline}")

        status = "pending"   # default status
        #  create new task row and add to todo_list
        new_task = np.array([[task, deadline, status]])
        todo_list = np.vstack([todo_list, new_task])   # add task in 2D array form(from top to bottom)
        save_tasks(username, todo_list) #save the tasks to a file 
        print(Fore.GREEN + "✅ Task added successfully! 🎉")
#----------------------------------------------------------------------------------------------------------- 
  
# 2. View all tasks
    elif choice == "2":
        todo_list = load_tasks(username)
        if len(todo_list) == 0: #check if todo_list is empty
           print(Fore.CYAN + "📭 No tasks found.")
        else:
            print(Fore.YELLOW + "\nAll Tasks:") #print all the tasks.
            for i in range(len(todo_list)):
                print(Fore.CYAN + f"{i+1}. {todo_list[i][0]} | Deadline: {todo_list[i][1]} | Status: {todo_list[i][2]}")
#-----------------------------------------------------------------------------------------------------------

# 3. Search tasks
    elif choice == "3":
        todo_list = load_tasks(username)
        if todo_list is None or len(todo_list) == 0:
            print(Fore.CYAN + "📭 No tasks available to search.")
        else:
            search_item = input(Fore.CYAN + "Enter task name to search: ").strip().lower()
            if search_item == "":
                print(Fore.RED + "⚠️ You must enter a task name to search.")
            else:
                results = []  # to store search results(as a list)
                for row in todo_list:
                    if search_item in str(row[0]).lower():
                        results.append(row)

                if not results:
                  print(Fore.RED + f"🔎 No tasks found matching '{search_item}'.")
                else:
                    print(Fore.YELLOW + f"🔎 Tasks matching '{search_item}':")
                    for task in results:
                       print(Fore.CYAN + f"- {task[0]} | Deadline: {task[1]} | Status: {task[2]}")
#-----------------------------------------------------------------------------------------------------------

#4. Edit tasks
    elif choice == "4":
        todo_list = load_tasks(username)
        if todo_list is None or len(todo_list) == 0:
            print(Fore.CYAN + "📭 No tasks to edit.")
        else:
            print(Fore.YELLOW + "\nYour Tasks:")
            for i in range(len(todo_list)):
                print(Fore.CYAN + f"{i+1}. {todo_list[i][0]} | (Deadline: {todo_list[i][1]}) | Status: {todo_list[i][2]}")

            task_number = input(Fore.CYAN + "Enter task number to edit: ").strip()
            if task_number == "" or not task_number.isdigit():
                print(Fore.RED + "❌ You must enter a valid task number. Task not edited.❌")
            else:
                task_number = int(task_number) - 1
                if 0 <= task_number < len(todo_list):
                    new_task_name = input(Fore.CYAN + "Enter new task name: ").strip()
                    if new_task_name != "":
                        todo_list[task_number, 0] = new_task_name
                        print(Fore.GREEN + "✅ Task name updated successfully!")
                    else:
                        print(Fore.RED + "⚠️ Keeping the current Task name.", todo_list[task_number, 0])
                        #ask for new deadline
                    new_deadline = input(Fore.CYAN + "Enter new Deadline: ").strip()
                    if new_deadline != "":
                          todo_list[task_number, 1] = new_deadline
                          print(Fore.GREEN + "✅ Deadline updated successfully!")
                    else:
                            print(Fore.RED + "⚠️ Keeping the current Deadline.", todo_list[task_number, 1])

                    #ask for new status
                    new_status = input(Fore.CYAN + "Enter a new status (pending/completed): ").strip().lower()
                    if new_status in ["pending", "completed"]:
                        todo_list[task_number, 2] = new_status
                        print(Fore.GREEN + "✅ Status updated successfully!")
                    else:
                        print(Fore.RED + "⚠️ Invalid status. Keeping the current status.", todo_list[task_number, 2])
                    save_tasks(username, todo_list)                   
                else:
                    print(Fore.RED + "🚫 Invalid task number.") 
#-----------------------------------------------------------------------------------------------------------

# 5. Remove tasks
    elif choice == "5":
        todo_list = load_tasks(username)
        if len(todo_list) == 0:
         print(Fore.CYAN + "📭 No tasks to remove.")
        else:
         print(Fore.YELLOW + "\nYour Tasks:")
         for i in range(len(todo_list)):
            print(Fore.CYAN + f"{i+1}. {todo_list[i][0]} | (Deadline: {todo_list[i][1]}) | Status: {todo_list[i][2]}")
        
        task_number = input(Fore.CYAN + "Enter task number to remove: ").strip()

        if task_number == "" or not task_number.isdigit():
            print(Fore.RED + "⚠️ You must enter a valid task number. Task not removed. ❌")
        else:
            task_number = int(task_number) - 1  # Convert to int & adjust for 0 index
            if 0 <= task_number < len(todo_list):
                removed_task = todo_list[task_number, 0]
                todo_list = np.delete(todo_list, task_number, axis=0)
                print(Fore.GREEN + f"✅ Task '{removed_task}' removed successfully!")
                save_tasks(username, todo_list)
            else:
                print(Fore.RED + "🚫 Invalid task number.")
#-----------------------------------------------------------------------------------------------------------

# 6. Mark task as completed
    elif choice == "6": 
        if len(todo_list) == 0:
            print(Fore.CYAN + "📭 No tasks to mark as completed.")
        else:
            # Display all tasks with thier status
            print(Fore.YELLOW + "\n📋 Your tasks and their status:") 
            for i in range(len(todo_list)):
                print(Fore.CYAN + f"{i+1}.{todo_list[i][0]} | (Deadline: {todo_list[i][1]}) | Status: {todo_list[i][2]}")

            task_number = int(input(Fore.CYAN + "Enter task number to mark as completed: ")) -1
            if todo_list[task_number, 2] == "completed":
                print(Fore.YELLOW + "ℹ️ This task is already marked as completed.")
            else:
            # check if task number is valid or not
              if 0<= task_number < len(todo_list):
                    todo_list[task_number, 2] = "completed"
                    print(Fore.GREEN + "✅ Task marked as completed:", todo_list[task_number, 0]) 
                    save_tasks(username, todo_list)
              else:
                   print(Fore.RED + "❌ Invalid task number.")
#-----------------------------------------------------------------------------------------------------------

# 7. Veiw only pending tasks
    elif choice == "7":
         save_tasks(username, todo_list)
         if len(todo_list) == 0:
             print(Fore.CYAN + "⚠️ No pending tasks found.")
         else: 
             pending = todo_list[todo_list[: , 2] == "pending"]
             if len(pending) == 0:
                 print(Fore.YELLOW + "✅ No tasks are pending. All tasks are done.")
             else:
                    print(Fore.YELLOW + "\n📋 Pending Tasks:")
                    for task in pending:
                        print(Fore.CYAN + f"-", task[0], "| Deadline:", task[1])
#-----------------------------------------------------------------------------------------------------------

# 8. Filter Tasks
    elif choice == "8":
        save_tasks(username, todo_list)
        if len(todo_list) == 0:
            print(Fore.YELLOW + "🔎 No tasks available to filter.")
        else:
            print(Fore.CYAN + " --- Filter Tasks --- ")
            print(Fore.CYAN + "1️⃣  Pending Tasks ")
            print(Fore.CYAN + "2️⃣  Completed Tasks ")
            print(Fore.CYAN + "3️⃣  All Tasks ")
            filter_choice = input(Fore.CYAN + "Enter your choice(1️⃣-3️⃣):  ")

            if filter_choice == "1":
                pending_tasks = todo_list[todo_list[:, 2] == "pending"]
                if len(pending_tasks) == 0:
                    print(Fore.YELLOW + "🔎 No Pending tasks found.")
                else:
                    print(Fore.CYAN + "\n📋 Pending Tasks:")
                    for task in pending_tasks:
                        print(Fore.CYAN + f"- ", task[0], "| Deadline: ", task[1])

            elif filter_choice == "2": 
                completed_tasks = todo_list[todo_list[:, 2] == "completed"]
                if len(completed_tasks) == 0:
                    print(Fore.YELLOW + "🔎 No Completed tasks found.")
                else:
                    print(Fore.CYAN + "\n📋 Completed Tasks:")
                    for task in completed_tasks:
                        print(Fore.CYAN + f"- ", task[0], "| Deadline: ", task[1]) 

            elif filter_choice == "3":
                if len(todo_list) == 0: 
                    print("🔎 No tasks available.")
                else:
                    print(Fore.CYAN + "\n 📋 All Tasks: ")
                    for task in todo_list:
                        print(Fore.CYAN + f"- ", task[0], "| Deadline: ", task[1], "| Status: ", task[2])
            else:
                print(Fore.RED + f"⚠️ Invalid choice '{filter_choice}' . Please select from 1 to 3.")            
#-----------------------------------------------------------------------------------------------------------
                        
# 9. View task stats
    elif choice == "9":
        save_tasks(username, todo_list)
        # If there are no tasks, we print a message:
        if len(todo_list) == 0:
            print(Fore.YELLOW + "⚠️ No tasks available to view Stats.")
        #otherwise, we calculate the stats:    
        else:
         total_tasks = todo_list.shape[0] # .shape[0] gives the number of rows in the todo_list
         completed_tasks = np.sum(todo_list[:, 2] == "completed") # tells you how many tasks are completed
         pending_task = np.sum(todo_list[:, 2] == "pending")  # tells you how many tasks are pending
         print(Fore.BLUE + "\n📊 Task Stats:")
         print(Fore.CYAN + "🗂️ Total tasks:", total_tasks)
         print(Fore.GREEN + "✅ Completed tasks:", completed_tasks)
         print(Fore.YELLOW + "⌛ Pending tasks:", pending_task)
#-----------------------------------------------------------------------------------------------------------

# 10. Pick a random task
    elif choice == "10":
        save_tasks(username, todo_list)
        if len(todo_list) == 0:
            print(Fore.CYAN + "🚫 No tasks available to pick randomly.")
            # in this firstly we check if task is pending or not, then we pick a random task(from available choices)
        else: 
             pending_task = todo_list[todo_list[:, 2] == "pending"]
             if len(pending_task) == 0:
                #if there is no pending task, we print a message:
                print(Fore.GREEN + "✅ All tasks are completed. No pending tasks to pick.")
             else:
              random_task = np.random.choice(pending_task[:, 0])
              print(Fore.YELLOW + "🎯 Randomly selected task:", random_task)
#-----------------------------------------------------------------------------------------------------------

# 11. Shuffle task order
    elif choice == "11":
        save_tasks(username, todo_list)
        if len(todo_list) < 1:
            print(Fore.CYAN + "🚫 No tasks to shuffle.")
             # in this firstly we check if task is pending or not, then we shuffle tasks(from available choices)
        else:
            pending_task = todo_list[todo_list[:, 2] == "pending"]
            if len(pending_task) == 0:
                #if there is no pending task, we print a message:
                print(Fore.GREEN + "✅ All tasks are completed. No pending tasks to shuffle.")
            else:
             #shuffled only those tasks which are pending
             np.random.shuffle(pending_task)
             print(Fore.YELLOW + "🔀 Shuffled tasks are:")
             for task in pending_task:
              print(Fore.YELLOW + f"{task[0]} | Deadline: {task[1]} | Status: {task[2]}")
#-----------------------------------------------------------------------------------------------------------

# 12. For Logout
    elif choice == "12":
        print(Fore.CYAN + "🚪 Logging Out. Thank you for using the To-Do List application! 🙏")
        return  #return to the login system
# Admin panels
    elif choice.lower() == "admin99": #hidden choice 
        admin_username = input("Enter the username(ADMIN): ")
        admin_password = input("Enter the password: ")
        if admin_username == "Abdullah_admin" and admin_password == "admincontroll":
            print(Fore.MAGENTA + Style.BRIGHT + "\n --- ADMIN PANEL --- \n")
            print(Fore.YELLOW + "1️⃣ View Feedback")
            print(Fore.YELLOW + "2️⃣ View All Users' Tasks") 
            admin_choice = input(Fore.MAGENTA + "Choose an admin option: ")
            if admin_choice == "1":
                view_feedback()
            elif admin_choice == "2":
                view_all_users_tasks()
            else:
                print(Fore.RED + "⚠️ Invalid admin option.")
        else:
            print(Fore.RED + "⚠️ Can't Login now, Unexpected Error. ")

    else:
       print(Fore.RED + "⚠️ Invalid choice. Please select from 1️⃣ to 1️⃣2️⃣.")
# Calling the login system function to start the application and returns you to the sign up or login system. 
if __name__ == "__main__":       
    login_system() 
