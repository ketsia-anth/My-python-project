from unittest.mock import patch
from tkinter import END

from main import (
    root,
    ouvrir_menu,
    ouvrir_commandes,
    ouvrir_stock,
    ouvrir_отчет,
    connexion,
    champ_login,
    champ_password
)

def test_root_exists():
    assert root is not None

def test_window_title():
    assert root.title() == "Авторизация"

def test_menu_window():
    ouvrir_menu()

    windows = [
        w for w in root.winfo_children()
        if w.winfo_class() == "Toplevel"
    ]

    assert any(
        w.title() == "Меню ресторана"
        for w in windows
    )

def test_orders_window():
    ouvrir_commandes()

    windows = [
        w for w in root.winfo_children()
        if w.winfo_class() == "Toplevel"
    ]

    assert any(
        w.title() == "Заказы"
        for w in windows
    )

def test_stock_window():
    ouvrir_stock()

    windows = [
        w for w in root.winfo_children()
        if w.winfo_class() == "Toplevel"
    ]

    assert any(
        w.title() == "Склад"
        for w in windows
    )

def test_report_window():
    ouvrir_отчет()

    windows = [
        w for w in root.winfo_children()
        if w.winfo_class() == "Toplevel"
    ]

    assert any(
        w.title() == "Отчет"
        for w in windows
    )

def test_login_success():

    champ_login.delete(0, END)
    champ_password.delete(0, END)

    champ_login.insert(0, "admin")
    champ_password.insert(0, "1234")

    with patch("main.messagebox.showinfo") as mock_info:
        connexion()
        mock_info.assert_called_once()

def test_login_failure():

    champ_login.delete(0, END)
    champ_password.delete(0, END)

    champ_login.insert(0, "wrong")
    champ_password.insert(0, "wrong")

    with patch("main.messagebox.showerror") as mock_error:
        connexion()
        mock_error.assert_called_once()