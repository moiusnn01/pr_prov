from tkinter import *
from tkinter import messagebox
from pr13_muzaleva_1 import startwin
from db.db_select import login_psw_select_one

# окно авторизации
root = Tk()
root.title("Вход в систему (Музалева М.Ю.)")
root.geometry("400x280")
root["bg"] = "#2B3E50"
root.resizable(False, False)


def close_root():
    root.destroy()


def login_action():
    login_val = entry_login.get().strip()
    psw_val = entry_psw.get().strip()

    auth_rows = login_psw_select_one(login_val)
    if auth_rows:
        data_psw = str(auth_rows[0]["psw"]).strip()
        data_role = auth_rows[0]["role"]

        if psw_val == data_psw:
            if data_role == "admin":
                messagebox.showinfo("Вход выполнен", "Добро пожаловать, администратор!")
            elif data_role == "user":
                print(f"Пользователь {login_val} вошёл")
                messagebox.showinfo("Вход выполнен", f"Добро пожаловать, {login_val}!")
            else:
                messagebox.showwarning("Доступ ограничен", "Неизвестная роль пользователя.")
                return

            root.withdraw()
            startwin(login_val)
            return

    if messagebox.askretrycancel("Ошибка", "Неверный логин или пароль.", detail="Повторить попытку?"):
        entry_login.delete(0, END)
        entry_psw.delete(0, END)


label_title = Label(root, text="🔐 Авторизация", fg="white", bg="#2B3E50", font=("Arial", 16, "bold"))
label_title.pack(pady=10)

frame_login = Frame(root, bg="#2B3E50")
frame_login.pack(pady=20)

img_login = PhotoImage(file="img/login.png")
lbl_img_login = Label(frame_login, image=img_login, bg="#2B3E50")
lbl_img_login.pack(side="left", padx=20)

entry_login = Entry(frame_login, font=("Arial", 12), width=25, bd=0)
entry_login.pack(ipady=5)

frame_psw = Frame(root, bg="#2B3E50")
frame_psw.pack(pady=20)

img_psw = PhotoImage(file="img/psw.png")
lbl_img_psw = Label(frame_psw, image=img_psw, bg="#2B3E50")
lbl_img_psw.pack(side="left", padx=20)

entry_psw = Entry(frame_psw, font=("Arial", 12), width=25, bd=0, show="*")
entry_psw.pack(side="left", ipady=4)

frame_buttons = Frame(root, bg="#2B3E50")
frame_buttons.pack(pady=25)

btn_cancel = Button(frame_buttons, text="Отмена", font=("Arial", 12), bg="#7F8C8D", fg="white", width=15, command=close_root)
btn_cancel.pack(side="left", padx=10)

btn_login = Button(frame_buttons, text="Войти", font=("Arial", 12), bg="#E74C3C", fg="white", width=15, command=login_action)
btn_login.pack(side="left", padx=10)

root.mainloop()