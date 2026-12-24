import json

def Error():
    print("Ошибка! Команда не прочитана!")

def Role():
    while True:
        role = input("Выберите пользователя: 1 - Гость, 2 - Администратор ")
        if role == "2":
            password = input("Введите пароль ")
            if password == "1234":
                return "Администратор"
            else:
                print("Неверный пароль!")
        if role == "1":
            return "Гость"
        if role != "1":
            if role != "2":
                Error()

def choice(role):
    print(f"Добро пожаловать, {role}!")
    with open("menu.json", "r", encoding="utf-8") as f:
        menu = json.load(f)

    if role == "Администратор":
        while True:
            act = input("1-Добавить, 2-Цена, 3-Удалить, 4-Стоп-лист, 5-Заказы, 0-Выход: ")
            if act == "1":
                cat = input("1 - Основа, 2 - Ингредиент: ")
                if cat in ["1", "2"]:
                    if cat == "1":
                        cat = "bases"
                    else:
                        cat = "ingredients"
                    name = input("Название: ")
                    price = input("Цена: ")
                    if price.isdigit():
                        menu[cat][name] = int(price)
                        print("Сделано")
                    else:
                        Error()
                else:
                    Error()
            if act == "2":
                cat = input("1 - Основа, 2 - Ингредиент: ")
                if cat in ["1", "2"]:
                    if cat == "1":
                        cat = "bases"
                    else:
                        cat = "ingredients"
                    print(menu[cat])
                    name = input("Название: ")
                    if name in menu[cat]:
                        price = input("Новая цена: ")
                        if price.isdigit():
                            menu[cat][name] = int(price)
                            print("Сделано")
                        else:
                            Error()
                    else:
                        Error()
                else:
                    Error()
            if act == "3":
                cat = input("1 - Основа, 2 - Ингредиент: ")
                if cat in ["1", "2"]:
                    if cat == "1":
                        cat = "bases"
                    else:
                        cat = "ingredients"
                    print(menu[cat])
                    name = input("Название: ")
                    if name in menu[cat]:
                        del menu[cat][name]
                        print("Сделано")
                    else:
                        Error()
                else:
                    Error()
            if act == "4":
                name = input("Название для стоп-листа: ")
                if name in menu["stop"]:
                    menu["stop"].remove(name)
                else:
                    menu["stop"].append(name)
                print("Сделано")
            if act == "5":
                with open("orders.json", "r", encoding="utf-8") as f:
                    print(json.load(f))
            if act == "0":
                break
            with open("menu.json", "w", encoding="utf-8") as f:
                json.dump(menu, f, ensure_ascii=False, indent=4)

    if role == "Гость":
        print("Ознакомьтесь с нашим меню:")
        for k, v in menu["bases"].items():
            if k not in menu["stop"]:
                print(f"{k}: {v}")
        while True:
            base = input("Выберите основу: ")
            if base in menu["bases"]:
                if base not in menu["stop"]:
                    break
                else:
                    Error()
            else:
                Error()
        cart = {}
        while True:
            total = menu["bases"][base]
            for k, v in cart.items():
                total = total + menu["ingredients"][k] * v
            print(f"Итого: {total}")
            act = input("1-Добавить, 2-Количество, 3-Удалить, 4-Заказать, 0-Выход: ")
            if act == "1":
                for k, v in menu["ingredients"].items():
                    if k not in menu["stop"]:
                        print(f"{k}: {v}")
                select = input("Что вы хотите заказать: ")
                if select in menu["ingredients"]:
                    if select not in menu["stop"]:
                        cart[select] = cart.get(select, 0) + 1
                        print("Сделано")
                    else:
                        Error()
                else:
                    Error()
            if act == "2":
                print(cart)
                select = input("Название: ")
                if select in cart:
                    cnt = input("Количество: ")
                    if cnt.isdigit():
                        cnt = int(cnt)
                        if cnt > 0:
                            cart[select] = cnt
                            print("Сделано")
                        else:
                            del cart[select]
                            print("Сделано")
                    else:
                        Error()
                else:
                    Error()
            if act == "3":
                print(cart)
                select = input("Название: ")
                if select in cart:
                    del cart[select]
                    print("Сделано")
                else:
                    Error()
            if act == "4":
                contact = input("Укажите ваш номер телефона: ")
                with open("orders.json", "r", encoding="utf-8") as f:
                    orders = json.load(f)
                order = {"contact": contact, "base": base, "cart": cart, "total": total}
                orders.append(order)
                with open("orders.json", "w", encoding="utf-8") as f:
                    json.dump(orders, f, ensure_ascii=False, indent=4)
                with open("receipt.txt", "w", encoding="utf-8") as f:
                    f.write(f"{contact}\n{base}\n{cart}\nИтого: {total}")
                print("Сделано")
                break
            if act == "0":
                break

role = Role()
choice(role)
