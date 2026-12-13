# Знайомство з ООП

**Мета:** навчитись використовувати основні принципи ООП, розглянути конструкції побудови класу, створення об'єктів та роботу з ними.

**Файли:** `lab_03_oop.py` (скрипт), `lab_03_oop.ipynb` (ноутбук).

## Хід роботи
1. Зробив два файли (`.py` та `.ipynb`), переніс туди клас `MyName` і запустив його.
2. У ноутбуці `lab_03_oop.ipynb` виконав приклади з лекцій.
3. Розібрався з кодом: у класі є спільна змінна `total_names`, конструктор `__init__`, властивості `@property`, звичайні методи, `@classmethod` і `@staticmethod`.
4. Дописав своє імʼя у список `names`.
5. Зробив індивідуальні завдання (опис нижче).

## Результат роботи програми
```
Розпочинаємо створювати обʼєкти!
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x7f6ff5ea67e0>
This is object attribute: Bohdan / 1
This is <class 'property'>: My name is Bohdan / Bohdan@itcollege.lviv.ua
This is <class 'method'> call: Bohdan@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x7f6ff5ea68a0>
This is object attribute: Marta / 2
This is <class 'property'>: My name is Marta / Marta@itcollege.lviv.ua
This is <class 'method'> call: Marta@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x7f6ff5ea6900>
This is object attribute: Anonymous / 4
This is <class 'property'>: My name is Anonymous / Anonymous@itcollege.lviv.ua
This is <class 'method'> call: Anonymous@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x7f6ff5ea6930>
This is object attribute: Nikita / 5
This is <class 'property'>: My name is Nikita / Nikita@itcollege.lviv.ua
This is <class 'method'> call: Nikita@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
We are done. We create 5 names! ??? Why 5?

--- Індивідуальні завдання ---
You say: Всім привіт!
Букв в імені: 6
Імен у списку: 4
Створено обʼєктів: 5
Nikita@gmail.com
Помилка: Ім'я може містити лише літери!
Nikita
User #5: Nikita (Nikita@itcollege.lviv.ua)
Записано у users.txt
```

Скріншот запуску програми (кінець виводу в терміналі):

![Результат запуску](screenshot_1.png)

## Відповіді на запитання
1. **Чому для `None` виходить обʼєкт з іменем `Anonymous`?** Конструктор перевіряє, чи `name` дорівнює `None`. Якщо так, викликається `anonymous_user()`, а цей метод створює обʼєкт з іменем `Anonymous`.
2. **Як поміняти текст привітання в `say_hello()`?** Треба передати свій текст у дужках, наприклад `say_hello("Всім привіт!")`. Без аргументу буде стандартний текст.
3. **Як порахувати букви в імені?** Я додав метод `name_length()`, який повертає `len(self.name)`.
4. **Чому імен у списку і створених обʼєктів різна кількість?** У списку 4 значення, а обʼєктів створено 5. Через `None` програма робить ще один додатковий обʼєкт усередині `anonymous_user()`, і лічильник рахує його також. Тому номера 3 у виводі немає.
5. **Як зробити першу літеру великою?** У конструкторі використав `name.capitalize()`.
6. **Як зробити, щоб можна було змінити частину після `@`?** У `create_email` додав параметр `domain`. За замовчуванням це `itcollege.lviv.ua`, але можна передати інший.
7. **Як не пропустити цифри та символи в імені?** Метод `isalpha()` перевіряє, чи там тільки літери. Якщо ні, виникає `ValueError`.
8. **Що робить `full_name`?** Повертає рядок у форматі `User #<id>: <name> (<email>)`.
9. **Що робить `save_to_file()`?** Відкриває файл у режимі `"a"` і дописує туди новий рядок, старі записи не стираються.

## Повний код
```python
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
```

## Висновок
Під час роботи я потренувався створювати класи та обʼєкти, працювати з конструктором, змінними, властивостями та різними видами методів. Також навчився перевіряти введене імʼя, викликати помилку та записувати дані у файл.
