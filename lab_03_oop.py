class MyName:
    """Клас для імені користувача: імʼя, номер (id) та пошта."""

    total_names = 0  # Class Variable: скільки всього обʼєктів створено

    def __init__(self, name=None) -> None:
        """Конструктор. Якщо імені немає, буде Anonymous."""
        if name is None:
            name = self.anonymous_user().name
        if not name.isalpha():  # тільки літери
            raise ValueError("Ім'я може містити лише літери!")
        self.name = name.capitalize()  # перша літера велика
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self) -> str:
        """Повертає імʼя"""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Повертає пошту"""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Повертає номер, імʼя та пошту одним рядком"""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain="itcollege.lviv.ua") -> str:
        """Створює пошту, частину після @ можна змінити"""
        return f"{self.name}@{domain}"

    def name_length(self) -> int:
        """Рахує кількість букв в імені"""
        return len(self.name)

    def save_to_file(self, filename="users.txt") -> None:
        """Дописує запис про користувача у файл"""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        """Створює анонімного користувача"""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Повертає текст привітання"""
        return f"You say: {message}"


print("Розпочинаємо створювати обʼєкти!")

names = ("Bohdan", "Marta", None, "Nikita")  # Nikita - моє імʼя
all_names = {name: MyName(name) for name in names}

for name, me in all_names.items():
    print(f"""{">*<"*20}
This is object: {me}
This is object attribute: {me.name} / {me.my_id}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
This is {type(me.create_email)} call: {me.create_email()}
This is static {type(MyName.say_hello)} with defaults: {me.say_hello()}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
{"<*>"*20}""")

print(f"We are done. We create {me.total_names} names! ??? Why {MyName.total_names}?")

# --- Індивідуальні завдання ---
print("\n--- Індивідуальні завдання ---")
me = all_names["Nikita"]

# 1. Своє привітання
print(me.say_hello("Всім привіт!"))

# 2. Кількість букв
print("Букв в імені:", me.name_length())

# 3. Порівняння кількості імен
print("Імен у списку:", len(names))
print("Створено обʼєктів:", MyName.total_names)

# 4. Інша пошта
print(me.create_email("gmail.com"))

# 5. Перевірка на помилку
try:
    MyName("Nikita123")
except ValueError as error:
    print("Помилка:", error)

# 6. Велика літера
print(MyName("nikita").name)

# 7. Повний запис
print(me.full_name)

# 8. Запис у файл
me.save_to_file()
print("Записано у users.txt")
