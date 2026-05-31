from tkinter import *
from tkinter import messagebox

def ouvrir_menu():
    fenetre = Toplevel()
    fenetre.title("Меню ресторана")
    fenetre.geometry("500x400")

    Label(
        fenetre,
        text="МЕНЮ РЕСТОРАНА",
        font=("Arial", 16, "bold")
    ).pack(pady=10)

    liste = Listbox(fenetre, width=40, height=10)
    liste.pack(pady=10)

    menu = [
        "Пицца Маргарита - 1200 руб.",
        "Пицца Пепперони - 1500 руб.",
        "Бургер - 900 руб.",
        "Кола - 300 руб.",
        "Сок - 400 руб."
    ]

    for item in menu:
        liste.insert(END, item)






def ouvrir_commandes():
    fenetre = Toplevel()
    fenetre.title("Заказы")
    fenetre.geometry("500x400")

    Label(
        fenetre,
        text="УПРАВЛЕНИЕ ЗАКАЗАМИ",
        font=("Arial", 16, "bold")
    ).pack(pady=20)

    Label(
        fenetre,
        text="Стол №3"
    ).pack()

    Label(
        fenetre,
        text="Пицца x2"
    ).pack()

    Label(
        fenetre,
        text="Кола x1"
    ).pack()

    Label(
        fenetre,
        text="Итого: 2700 руб."
    ).pack(pady=20)

def ouvrir_stock():
    fenetre = Toplevel()
    fenetre.title("Склад")
    fenetre.geometry("500x400")

    Label(
        fenetre,
        text="СКЛАД",
        font=("Arial", 16, "bold")
    ).pack(pady=20)

    Label(
        fenetre,
        text="Сыр - 20 кг"
    ).pack()

    Label(
        fenetre,
        text="Мясо - 15 кг"
    ).pack()

    Label(
        fenetre,
        text="Помидоры - 30 кг"
    ).pack()

def ouvrir_отчет():
    fenetre = Toplevel()
    fenetre.title("Отчет")
    fenetre.geometry("500x400")

    Label(
        fenetre,
        text="ОТЧЕТ О ПРОДАЖАХ",
        font=("Arial", 16, "bold")
    ).pack(pady=20)

    Label(
        fenetre,
        text="Количество заказов: 12"
    ).pack()

    Label(
        fenetre,
        text="Общий доход: 35400 руб."
    ).pack()

def menu_principal():

    principal = Toplevel()

    principal.title("Система управления рестораном")
    principal.geometry("700x500")

    Label(
        principal,
        text="СИСТЕМА УПРАВЛЕНИЯ РЕСТОРАНОМ",
        font=("Arial", 18, "bold")
    ).pack(pady=20)

    Button(
        principal,
        text="Меню",
        width=25,
        command=ouvrir_menu
    ).pack(pady=10)

    Button(
        principal,
        text="Заказы",
        width=25,
        command=ouvrir_commandes
    ).pack(pady=10)

    Button(
        principal,
        text="Склад",
        width=25,
        command=ouvrir_stock
    ).pack(pady=10)

    Button(
        principal,
        text="Отчеты",
        width=25,
        command=ouvrir_отчет
    ).pack(pady=10)

def connexion():

    login = champ_login.get()
    password = champ_password.get()

    if login == "admin" and password == "1234":

        messagebox.showinfo(
            "Успех",
            "Вход выполнен успешно"
        )

        menu_principal()

    else:

        messagebox.showerror(
            "Ошибка",
            "Неверный логин или пароль"
        )

root = Tk()

root.title("Авторизация")
root.geometry("400x300")

Label(root, text="Логин").pack(pady=5)

champ_login = Entry(root)
champ_login.pack()

Label(root, text="Пароль").pack(pady=5)

champ_password = Entry(root, show="*")
champ_password.pack()

Button(
    root,
    text="Войти",
    command=connexion
).pack(pady=20)
if __name__ == "__main__":

 root.mainloop()