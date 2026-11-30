import json
from pathlib import Path

FILE_PATH = Path(__file__).parent / "users.json"

logined = False
current_user = ""

def save_users():
    with open(FILE_PATH, "w", encoding="utf-8") as file:  
        json.dump(users, file, ensure_ascii=False, indent=4)

def load_users():
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file: 
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

users = load_users()

def task_menu(user):
    print("=== меню задач ===")
    choose = input("'1' - показать задачи\n'2' - добавить задачу\n'3' - редактировать задачу\n")
    match(choose):
        case "1":
            print()
            show_tasks(user)
        case "2":
            print()
            add_task(user)
        case "3":
            print()
            edit_task(user)
    save_users()

def show_tasks(user):
    if "tasks" in users[user]:
        с = 1
        for title, description in users[user]["tasks"].items():
            print(f"№ {с}")
            print(title)
            print(description)
            print()
            с = с+1
    else:
        print (f"У пользователя {user} нет активных задач")
    save_users()

def add_task(user):
    if "tasks" not in users[user]:
        users[user]["tasks"] = {}
    task_name = input("Введите название задачи\n").strip()
    if task_name == "":
        task_count = len(users[user]["tasks"])
        task_name = (f"Задача {task_count+1}")
    if task_name in users[user]["tasks"]:
        print("Такая задача уже есть!")
        add_task(user)
    else:
        task_desc = input("Введите описание задачи\n").strip()
        users[user]["tasks"].update({task_name: task_desc})
    save_users()

def edit_task(user):
        if "tasks" not in users[user]:
            print("Нет задач для редактирования")
            pass
        else:
            show_tasks(user)
            taks_num = input("Напишите номер задачи, которую хотите изменить\n").strip()
            if not taks_num.isdigit() or int(taks_num) < 1 or int(taks_num) > len(users[user]["tasks"]):
                print("Вы ввели неверный номер задачи")
                pass
            index = int(taks_num)-1
            key = list(users[user]["tasks"])[index]
            print (f"Выбрана задача '{key}'")
            choose = input("'1' - изменить название задачи\n'2' - изменить описание задачи\n'3' - удалить задачу\n")
            match(choose):
                case "1":
                    new_task_name = input("Введите новое название задачи\n").strip()
                    items = list(users[user]["tasks"].items())
                    items[index] = (new_task_name, items[index][1])
                    users[user]["tasks"] = dict(items)
                    print(f"Название задачи изменено на: '{new_task_name}'\n")
                case "2":
                    new_task_desc = input("Введите новое описание задачи\n")
                    users[user]["tasks"][key] = new_task_desc
                    print(f"Описание задачи изменено на:'{users[user]["tasks"][key]}'\n")
                case "3":
                    del users[user]["tasks"][key] 
                    print("Задача удалена\n")
            save_users()



def reg():
    print ("=== регестрация ===")

    login = input("Введите логин: ").strip().lower()
    if login == "":
        print("Некоректный логин")
        pass
    elif login in users:
        print("Такой логин уже занят")
        pass
    else:
        password = input("Введите пароль: ").strip()
        users[login] = {"password": password}
        global current_user
        current_user = login

        global logined
        logined = True
        save_users()
    print()      

def login():
    print ("=== вход в аккаунт ===")

    login = input("Введите логин: ").strip().lower()
    if login not in users:
        print("Такого логина нет")
        pass
    else:
        password = input("Введите пароль: ").strip()
        if password in users[login]["password"]:
            print("Вы вошли в аккаунт!")

            global current_user
            current_user = login

            global logined
            logined = True  
            save_users()
            
        else:
            print("Неверный пароль!")
            pass
    print()
            
while (True):
    if logined == False:
        print ("Task manager\n'1'-зарегатся\n'2'-войти")
        choose = input("Выбор действия: ")
        match(choose):
            case "1": 
                reg()
            case "2":
                login()
            case _:
                print("Такого выбора нет")
    else: 
        print (f"Привет {current_user}!")
        print()
        choose = input("'1' - меню задач\n'2' - выйти из аккаунта\n")
        match(choose):
            case "1":
                 task_menu(current_user)
            case "2":
                logined = False
                current_user = ""
                print("\nВы успешно вышли из аккаунта\n")
                
            case _:
                print("Такого выбора нет")