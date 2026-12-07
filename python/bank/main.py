logined = False
current_user = None

# Создание класса пользователь

class User:
    # Создание пользователя
    def __init__(self, username, login ,password):
        self.username = username
        self.login = login.strip()
        self.password = password
        self.accounts = {"Основной" : 0.0}

    # Приветсвие пользователя
    def hello_user(self):
        print(f"\nЗдраствйте {self.username}\n")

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
    
    choice = input("'1' - Посмотреть баланс\n'2' - Операции с балансом\n'3' - Операции со счетами\n'4' - выйти из аккаунта\nВыбор: ")
    match choice:
        case "1":
            print(f"\nВаш баланс: {current_user.accounts["Основной"]} руб.\n")
        case "2":
            operation_with_user_balance(current_user)
        case "3":
            account_menu(current_user)
        case "4":
            print("Выход из аккаунта\n")
            return "logout"
        case _:
            print("Неверный выбор\n")
    return None

# Функция с операциями с балансом пользователя

def operation_with_user_balance(current_user):
    choice = input("'1' - Пополнить баланс\n'2' - Переводы\n'3' - выход\nВыбор: ")
    match choice:
        case "1":
            print(f"Ваш баланс: {current_user.accounts["Основной"]} руб.\n")
            sumup = float(input("Введите сумму для пополнения: "))
            current_user.accounts["Основной"] = current_user.accounts["Основной"] + sumup
            print("Ваш баланс успешно пополнен!\n")
            print(f"Ваш баланс: {current_user.accounts["Основной"]} руб.\n")
        case "2":
            transfers(current_user)
        case "3":
            print("Выход\n")
        case _:
            print("Неверный выбор\n")
    return None

def transfers(current_user):
    print("\n=== Меню переводов ===\n")
    choice = input("'1' - Перевести по логину\n'2' - Перевести с счета\n'3' - свободный перевод\n'4' - выход\nВыбор: ").strip().lower()
    match choice:
        case "1":
            transfer(current_user,"Основной","login")
        case "2":
           transfer(current_user,"Накопительный счет",None)
        case "3":
            transfer(current_user, None, None)
        case _:
            print("Неверный выбор\n")

def show_accounts(current_user):
    for index, (account_name, balance) in enumerate(current_user.accounts.items(), start=1):
        print(f"{index}. {account_name}: {balance} руб.")

def transfer(current_user, selected_account, to_account):
    while True:
        if selected_account is None:
            show_accounts(current_user)
            accounts_list = list(current_user.accounts.keys())
            try:
                choice = int(input("Введите номер счета для списания: ")) - 1
                
                # Проверяем, что введенный индекс существует в списке
                if 0 <= choice < len(accounts_list):
                    sender = accounts_list[choice]
                    selected_account = sender  # Сохраняем НАЗВАНИЕ счета (ключ)
                else:
                    print("Счета с таким номером не существует.")
                    continue
            except ValueError:
                print("Ошибка! Нужно ввести целое число.")
                continue
            
            choise = input("Вы хотите перевести на:\n'1' - чужой счет\n'2' - свой счет\nВыбор: ")
        else:
            sender = selected_account
            if to_account == "login":
                choise = "1"
            elif to_account == "Накопительный счет":
                getter = current_user.username
                getter_username = current_user.username
                target_dict = current_user.accounts
                target_key = "Накопительный счет"
                break
            else:
                choise = "2"

        match choise:
            case "1":
                while True:
                    getter = input("Введите логин для перевода (для отмены введите 'отмена'): ").strip().lower()
                    if getter == "отмена":
                        return
                    elif getter not in bank.clients:
                        print("Пользователь с таким логином не найден. Попробуйте ещё раз\n")
                        continue
                    elif getter == current_user.login:
                        print("Перевод отменен. Вы ввели свой же логин. Введите другой логин.\n")
                        continue
                    else:
                        target_user = bank.clients[getter]
                        getter_username = target_user.username
                        target_dict = target_user.accounts
                        target_key = "Основной"
                        break
                break

            case "2":
                while True:
                    show_accounts(current_user)
                    accounts_list = list(current_user.accounts.keys())
                    try:
                        user_input = input("Введите номер счета для зачисления (для отмены введите 'отмена'): ").strip()
                        if user_input.lower() == "отмена":
                            return
                        
                        choice_to = int(user_input) - 1
                        
                        if 0 <= choice_to < len(accounts_list):
                            getter = accounts_list[choice_to]
                            getter_username = current_user.username
                            target_dict = current_user.accounts
                            target_key = getter
                            
                            if sender == target_key:
                                print("Нельзя переводить с того же счета на тот же!\n")
                                continue
                            break
                        else:
                            print("Счета с таким номером не существует.")    
                            continue
                    except ValueError:
                        print("Ошибка! Нужно ввести целое число.")
                        continue
                break
        break
    

    # Проверка баланса и проведение перевода
    current_balance = current_user.accounts[sender]
    print(f"Ваш баланс на счете '{sender}': {current_balance} руб.\n")
    
    try: 
        sum_transfer = float(input("Введите сумму перевода: "))
    except ValueError:
        print("Пожалуйста введите число\n")
        return

    if sum_transfer <= 0:
        print("Сумма перевода должна быть больше нуля!\n")
        return
    elif sum_transfer > current_balance:
        print("Сумма перевода больше чем ваш баланс!\n")
        return
    else:
        y_n = input(f"Всё указано верно?\nСумма перевода: {sum_transfer} руб.\nПолучатель: {getter}\nда/нет\n").lower().strip()
        if y_n not in ("да", "yes"):
            print("Операция отменена")
            return
        else:
            current_user.accounts[sender] -= sum_transfer
            target_dict[target_key] += sum_transfer
            print(f"Перевод {sum_transfer} руб. со счета '{sender}' пользователя {current_user.username}\nна счет '{target_key}' пользователя {getter_username}\nПрошел успешно!\n")
            return

def account_menu(current_user):
    print("\n=== Меню счетов ===\n")
    choise = input("'1' - Просомтреть текущие счета\n'2' - Открыть счёт\n'3' - Закрыть счёт\n'4' - Выход\nВыбор: ").lower().strip()
    match (choise):
        case "1":
            show_accounts(current_user)
        case "2":
            if "Накопительный счет" in current_user.accounts:
                print("У выс уже есть открытый счет")
            else:
                print("Вы можете открыть 'Накопительный счет'")
                y_n = input("Открыть?\nда/нет\n").lower().strip()
                if y_n not in ("да", "yes"):
                    print("Открытие счета отменено")
                else:
                    current_user.accounts.update({"Накопительный счет": 0.0})
                    print("Накопительный счет успешно открыт!")
                    if current_user.accounts["Основной"] > 0:
                        y_n = input("Хотите пополнить счет?\nда/нет\n")
                        if y_n not in ("да", "yes"):
                            print("Пополнение счета отменено")
                        else:
                            transfer(current_user,"Основной","Накопительный счет")
        case "3":
            index = 1
            for account_name, balance in current_user.accounts.items():
                if account_name != "Основной":
                    print(f"{index}. {account_name}: {balance} руб.")
                    index += 1
            if len(current_user.accounts) == 1 and "Основной" in current_user.accounts:
                print("Нет счетов для удаления")
            else:
                while True:
                    accounts_list = list(current_user.accounts.keys())
                    try:
                        choice = int(input("Введите номер счета для списания: "))
                        
                        # Проверяем, что введенный индекс существует в списке
                        if 0 <= choice < len(accounts_list):
                            selected_account = accounts_list[choice]   # Сохраняем НАЗВАНИЕ счета (ключ)
                        else:
                            print("Счета с таким номером не существует.")
                            continue
                    except ValueError:
                        print("Ошибка! Нужно ввести целое число.")
                        continue
                    y_n = input(f"Вы уверены, что хотите закрыть {selected_account}\nда/нет\n").lower().strip()
                    if y_n not in ("да", "yes"):
                        print("Удаление отменено")
                        break
                    else:
                        delete_sum = current_user.accounts.pop(selected_account)
                        main_sum = current_user.accounts["Основной"]
                        current_user.accounts["Основной"] = main_sum + delete_sum
                        print(f"Счет '{selected_account}' был успешно закрыт.\nДеньги с удалённого счета\nбыли переведены на ваш основной счет\n")
                        break

# Основная часть приложения
bank = Bank()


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
        
