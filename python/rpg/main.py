from abc import ABC, abstractmethod

class Item(ABC):
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self,item):
        self.items.append(item)

    def show_items(self):
        for item in self.items:
            print(f"{item.name} — {item.price} золота")

    def delete_item(self, name):
        for item in self.items:
            if item.name == name:
                self.items.remove(item)
                print(f"{name} удалён из инвентаря!")
                return
        print(f"Предмета {name} нет в инвентаре!")

    def get_total_price(self):
        total = 0
        for item in self.items:
            total += item.price
        return total
    
    def __len__(self):
        return len(self.items)


class Character(ABC):
    def __init__(self, name, health=100):
        self.__name = name
        self.health = health
        self.inventory = Inventory()

    @property
    def name(self):
        return self.__name

    def introduce(self):
        print(f"Привет, я {self.name} и у меня {self.health} здоровья")

    def take_damage(self, damage):
        if damage <= 0:
            print("Урон должен быть положительным!")
            return

        self.health -= damage

        if self.health < 0:
            self.health = 0

        print(f"{self.name} получил {damage} урона")
        print(f"Текущее здоровье: {self.health}")

    @abstractmethod
    def attack(self):
        pass

class Potion(Item):
    def use(self):
        pass

class Warrior(Character):
    def __init__(self, name, strength, health=100):
        super().__init__(name, health)
        self.strength = strength
    def attack(self):
        print("Воин ударил мечом")

class Mage(Character):
    def __init__(self, name,mana,health=100):
        super().__init__(name, health)
        self.mana = mana
    def cast_spell(self):
        print(f"{self.name} применяет заклинание")
    def attack(self):
            print(f"Маг {self.name} атакует заклинанием!")

class Archer(Character):
    def __init__(self, name, arrows, health=100):
        super().__init__(name, health)
        self.arrows = arrows
    def attack(self):
        if self.arrows <= 0:
            print("Стрел нет!")
            return
        print(f"Лучник {self.name} стреляет из лука!")
        self.arrows -= 1
        print(f"Стрел осталось: {self.arrows}")


warrior = Warrior("Артур", 25)
mage = Mage("Мерлин", 100)
archer = Archer("Легалас", 1)

sword = Item("Меч",1488)
potion = Item("Зелье", 100)

warrior.inventory.add_item(sword)
warrior.inventory.add_item(potion)

print(warrior.inventory.get_total_price())
print(len(warrior.inventory))

mage.inventory.add_item(potion)
mage.inventory.show_items()

archer.attack()
archer.attack()

warrior.introduce()
warrior.attack()
warrior.take_damage(50)

mage.introduce()
mage.attack()
mage.cast_spell()
        




# class Book:
#     def __init__(self, title, author, pages,is_read = False):
#         self.title = title
#         self.author = author
#         while pages <= 0:
#             pages = int(input("Введите корректное число страниц: "))
#         self.pages = pages
#         self.is_read = is_read

#     def show_book(self):
#         print(f"Книга: {self.title}\nАвтор: {self.author}\nСтраниц: {self.pages}\nПрочитано: {self.is_read}\n")

#     @property
#     def pages(self):
#         return self.__pages

#     @pages.setter
#     def pages(self, new_pages):
#         if new_pages <= 0:
#             print("Количество страниц должно быть положительным")
#             return 
#         self.__pages = new_pages

#     def add_pages(self, amount):
#         while amount <= 0:
#             amount = int(input("Введите корректное число страниц: "))
#         self.pages += amount
#         print(f"Теперь в книге {self.pages} страниц")

#     def mark_as_read(self):
#         self.is_read = True
#         print(f"Книга {self.title} прочитана!")

#     def mark_as_unread(self):
#         self.is_read = False
#         print(f"Книга {self.title} ещё не прочитана")

# book1 = Book("Король в жёлтом", "Я", 400)
# book2 = Book("Король в да", "Я", 0)


