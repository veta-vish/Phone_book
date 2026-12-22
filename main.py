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
    # Проверяем, чтобы имя не было пустым.
    while True:
        name = input("Введите имя: ").strip()
 
        if name != "":
            break
        else:
            print("Имя не может быть пустым!")
 
    # Проверяем номер телефона.
    while True:
        phone = input("Введите номер телефона: ").strip()
 
        # Считаем количество цифр в номере.
        digits = ""
 
        for symbol in phone:
            if symbol.isdigit():
                digits += symbol
 
        # Проверяем длину номера.
        if phone == "":
            print("Номер телефона не может быть пустым!")
        elif len(digits) < 10 or len(digits) > 15:
            print("Номер должен содержать от 10 до 15 цифр!")
        else:
            break
 
    return [name, phone]