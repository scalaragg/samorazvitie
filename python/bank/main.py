logined = False
current_user = None

# Создание класса пользователь

class User:
    # Создание пользователя
    def __init__(self, username, login ,password):
        self.username = username
        self.login = login.strip()
        self.password = password
        self.balance = 0

    # Приветсвие пользователя
    def hello_user(self):
        print(f"Здраствйте {self.username}\n")

# Создание класса банк

class Bank:
    def __init__(self):
        # Создание словаря с пользователями
        self.clients = {}

    # Создание пользователя внутри класса банк

    def create_user(self):

        username = input("Введите ваше имя\n").strip()
        login = input("Введите ваш логин\n").strip().lower()
        password = input("Введите ваш пароль\n").strip()

        new_user = User(username, login, password)
        self.clients[login] = new_user
        print(f"Пользователь {username} успешно зарегистрирован в банке!")
        self.login_user(login, password)

    # Вход в аккаунт 

    def login_user(self,login,password):
        if login != "" and password != "":
            pass
        else:
            login = input("Введите ваш логин\n").lower().strip()
            password = input("Введите ваш пароль\n").strip()
        if login in self.clients and self.clients[login].password == password:
            global logined, current_user
            current_user = self.clients[login]
            logined = True
        else:
            if login not in self.clients:
                print("Неверный логин")
            else:
                print("Неверный пароль")

# Функция которая показывает зарегестрированным пользователям меню действий

def show_guest_menu(bank):
    choice = input("'1' - зарегистрироваться\n'2' - войти в аккаунт\n'3' - выход\nВыбор: ")
    match choice:
        case "1":
            bank.create_user()
        case "2":
            bank.login_user("","")
        case "3":
            return "exit"
        case _:
            print("Неверный выбор.\n")
    return None

# Функция которая показывает новым или незарегестрированным пользователям меню действий

def show_user_menu(current_user):
    current_user.hello_user()
    
    choice = input("'1' - Посмотреть баланс\n'2' - Операции с балансом\n'3' - выйти из аккаунта\nВыбор: ")
    match choice:
        case "1":
            print(f"Ваш баланс: {current_user.balance} руб.\n")
        case "2":
            operation_with_user_balance(current_user)
        case "3":
            print("Выход из аккаунта\n")
            return "logout"
        case _:
            print("Неверный выбор\n")
    return None

def operation_with_user_balance(current_user):
    choice = input("'1' - Пополнить баланс\n'2' - Переводы\n'3' - создать счет\n'4' - выход\nВыбор: ")
    match choice:
        case "1":
            print(f"Ваш баланс: {current_user.balance} руб.\n")
            sumup = float(input("Введите сумму для пополнения: "))
            current_user.balance = current_user.balance + sumup
            print("Ваш баланс успешно пополнен!\n")
            print(f"Ваш баланс: {current_user.balance} руб.\n")
        case "2":
            transfers(current_user)
        case "4":
            print("Выход\n")
        case _:
            print("Неверный выбор\n")
    return None

def transfers(current_user):
    choice = input("'1' - Перевести по логину\n'2' - Перевести с счета на счет\n'3' - выход\nВыбор: ")
    match choice:
        case "1":
            while(True):
                s_login = input("Введите логин для перевода: ").strip().lower()
                if s_login not in bank.clients:
                    print("Пользователь с таким логином не найден. Попробуйте ещё раз\n")
                    continue
                if s_login == current_user.login:
                    y_n = input("Вы уверены, что хотите перевести деньги самому себе? да/нет\n").lower().strip()
                    if y_n not in ("да", "yes"):
                        print("Перевод отменен. Введите другой логин.\n")
                        continue
                print(f"Ваш баланс: {current_user.balance} руб.\n")
                try: 
                    sum_transfer = float(input("Введите сумму перевода: "))
                except ValueError:
                    print("Пожалуйста введите число\n")
                    continue
                if sum_transfer <= 0:
                    print("Сумма перевода должна быть больше нуля!\n")
                    continue
                elif sum_transfer > current_user.balance:
                    print("Сумма перевода больше чем ваш баланс!\n")
                    continue
                else:
                    y_n = input(f"Всё указано верно?\nСумма перевода: {sum_transfer} руб.\nПолучатель: {s_login}\nда/нет\n").lower().strip()
                    if y_n == "да" or y_n == "yes":
                        current_user.balance = current_user.balance - sum_transfer
                        bank.clients[s_login].balance = bank.clients[s_login].balance + sum_transfer
                        print(f"Перевод {sum_transfer} руб. на счет пользователя {bank.clients[s_login].username} выполнен успешно!\n")
                        print(f"\nВаш баланс: {current_user.balance} руб.\n")
                        break
                    else:
                        print("Перевод отменен")
                        break
        case _:
            print("Неверный выбор\n")

bank = Bank()

# Основная часть приложения

while True:
    print(" === БАНК === ")
    if not logined:
        result = show_guest_menu(bank)
        if result == "exit":
            break
    else:
        result = show_user_menu(current_user)
        if result == "logout":
            logined = False
            current_user = None
        



