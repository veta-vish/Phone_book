# Телефонный справочник
 
import os
 
# Создаём пустой список, в котором будут храниться контакты.
# Каждый контакт состоит из имени и номера телефона.
contacts = []
 
# Получаем путь к папке, в которой находится main.py.
# Файл contacts.txt будет создаваться в этой же папке.
file_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "contacts.txt"
)

# Ввод данных
def input_contact():
    # Проверяем, чтобы имя не повторялось.
    while True:
        name = input("Введите имя: ").strip()
 
        if name == "":
            print("Имя не может быть пустым!")
            continue
 
        name_exists = False
 
        for contact in contacts:
            if contact[0].lower() == name.lower():
                name_exists = True
                break
 
        if name_exists:
            print("Такое имя уже есть в справочнике! Введите другое.")
        else:
            break
 
    # Проверяем номер телефона.
    while True:
        phone = input("Введите номер телефона: ").strip()
 
        digits = ""
 
        for symbol in phone:
            if symbol.isdigit():
                digits += symbol
 
        if len(digits) < 10 or len(digits) > 15:
            print("Номер должен содержать от 10 до 15 цифр!")
            continue
 
        phone_exists = False
 
        for contact in contacts:
            if contact[1] == phone:
                phone_exists = True
                break
 
        if phone_exists:
            print("Такой номер уже есть в справочнике! Введите другой.")
        else:
            break
 
    return [name, phone]

# Загрузка контактов из файла
def load_contacts():
    try:
        # Открываем файл для чтения.
        file = open(file_path, "r", encoding="utf-8")
 
        # Читаем файл построчно и добавляем контакты в список.
        for line in file.readlines():
            # Убираем перенос строки и разделяем данные по табуляции.
            contact = line.rstrip("\n").split("\t")
 
            # Проверяем, что в записи есть имя и телефон.
            if len(contact) == 2:
                if contact[0].strip() != "" and contact[1].strip() != "":
                    contacts.append(contact)
 
        file.close()
 
    # Если файла ещё нет, выводим сообщение.
    except FileNotFoundError:
        print("Файл с контактами пока не создан.")

# Сохранение контактов в файл
def save_contacts():
    # Открываем файл для записи.
    # Если файла нет, он будет создан автоматически.
    file = open(file_path, "w", encoding="utf-8")
 
    # Записываем каждый контакт в отдельную строку.
    for contact in contacts:
        # Имя и телефон разделяются символом табуляции.
        file.write(f"{contact[0]}\t{contact[1]}\n")
 
    file.close()

# Добавление контакта
def add_contact():
    print("\n--- Добавление контакта ---")
 
    # Получаем проверенные данные.
    contact = input_contact()

     # Проверяем, существует ли такой контакт.
    for existing_contact in contacts:
 
        # Проверяем совпадение имени.
        if existing_contact[0].lower() == contact[0].lower():
            print("Контакт с таким именем уже существует!")
            return
 
        # Проверяем совпадение номера телефона.
        if existing_contact[1] == contact[1]:
            print("Контакт с таким номером телефона уже существует!")
            return
 
    # Добавляем контакт в общий список.
    contacts.append(contact)
 
    # Сохраняем обновлённый список в файл.
    save_contacts()
 
    print("Контакт добавлен!")
    
# Показ всех контактов
def show_contacts():
    # Проверяем, есть ли контакты в справочнике.
    if len(contacts) == 0:
        print("Справочник пуст.")
    else:
        print("\n--- Список контактов ---")
 
        # Перебираем список и выводим каждый контакт.
        for i in range(len(contacts)):
            print(f"{i + 1}. Имя: {contacts[i][0]}, "
                  f"Телефон: {contacts[i][1]}")

# Поиск контакта
def search_contact():
    # Получаем запрос для поиска.
    search_text = input("Введите имя или номер телефона: ").strip()
 
    # Проверяем, чтобы запрос не был пустым.
    if search_text == "":
        print("Запрос для поиска не может быть пустым!")
        return
 
    # Переменная показывает, удалось ли найти контакт.
    found = False
 
    # Проверяем каждый контакт из списка.
    for contact in contacts:
 
        # Ищем совпадение по имени или номеру телефона.
        if (search_text.lower() in contact[0].lower()
                or search_text in contact[1]):
 
            print(f"Имя: {contact[0]}, Телефон: {contact[1]}")
            found = True
 
    # Если совпадений нет, сообщаем об этом пользователю.
    if not found:
        print("Контакт не найден.")

# Редактирование контактов
def edit_contact():
    # Перед редактированием показываем список контактов.
    show_contacts()
 
    # Если список пуст, завершаем функцию.
    if len(contacts) == 0:
        return
 
    try:
        # Пользователь выбирает номер контакта для изменения.
        number = int(input("Введите номер контакта для редактирования: "))
 
        # Проверяем, существует ли контакт с таким номером.
        if number >= 1 and number <= len(contacts):
            print("Введите новые данные:")
 
            # Получаем проверенные новые данные.
            contact = input_contact()
 
            # Заменяем старые данные новыми.
            # number - 1 используется, потому что индексация начинается с нуля.
            contacts[number - 1] = contact
 
            # Сохраняем изменения в файле.
            save_contacts()
 
            print("Контакт изменён!")
        else:
            print("Неверный номер контакта.")
 
    # Обрабатываем ошибку, если вместо числа введён текст.
    except ValueError:
        print("Необходимо ввести число.")

# Удаление контакта
def delete_contact():
    # Показываем список, чтобы пользователь мог выбрать контакт.
    show_contacts()
 
    if len(contacts) == 0:
        return
 
    try:
        number = int(input("Введите номер контакта для удаления: "))
 
        # Проверяем правильность введённого номера.
        if number >= 1 and number <= len(contacts):
            # Удаляем выбранный контакт из списка.
            contacts.remove(contacts[number - 1])
 
            # Сохраняем список без удалённой записи.
            save_contacts()
 
            print("Контакт удалён!")
        else:
            print("Неверный номер контакта.")
 
    except ValueError:
        print("Необходимо ввести число.")

# Сортировка контактов
def sort_contacts():
    # Сортируем список контактов в алфавитном порядке.
    contacts.sort()
 
    # Сохраняем отсортированный список в файл.
    save_contacts()
 
    print("Контакты отсортированы по имени.")

# Загружаем контакты из файла перед запуском меню.
load_contacts()
 
# Главное меню программы
# Цикл позволяет пользователю выполнять несколько действий подряд.
while True:
    print("\n===== ТЕЛЕФОННЫЙ СПРАВОЧНИК =====")
    print("1. Добавить контакт")
    print("2. Показать все контакты")
    print("3. Найти контакт")
    print("4. Редактировать контакт")
    print("5. Удалить контакт")
    print("6. Сортировать контакты")
    print("0. Выход")
 
    # Получаем выбранный пункт меню.
    choice = input("Выберите действие: ")
 
    # В зависимости от выбора вызываем нужную функцию.
    if choice == "1":
        add_contact()
 
    elif choice == "2":
        show_contacts()
 
    elif choice == "3":
        search_contact()
 
    elif choice == "4":
        edit_contact()
 
    elif choice == "5":
        delete_contact()
 
    elif choice == "6":
        sort_contacts()
 
    elif choice == "0":
        # Перед завершением программы сохраняем контакты.
        save_contacts()
        print("Контакты сохранены. Выход из программы.")
        break
 
    else:
        print("Неверный выбор. Попробуйте ещё раз.")