from tkinter import *
from tkinter import ttk, filedialog, messagebox

from db.db_select import users_select_all, users_select_all_ball, predmet_select_all, type_select_all, name_method_select, info_name_method_select, login_psw_select_one
from db.db_delete import delete_ball
from db.db_insert import ball_insert, predmet_insert
from db.db_update import update_method, update_user_info


def startwin(user):
    main_root = Tk()
    main_root.title("Провоторова Д.С")
    main_root.geometry("600x450")
    main_root["bg"] = "#CFCFCF"

    info_user = {"age": "возраст", "phone": "телефон", "height": "рост", "result": "оценки"}

    # меню
    def exit_app():
        main_root.destroy()

    def o_prog():
        print("Разработано для просмотра оценок")

    def rukovodstvo():
        print("Нажмите кнопку -Обновить- чтобы обновить данные")

    def open_file_dialog():
        try:
            focused_name = str(main_root.focus_get())
            if ".!notebook.!frame" in focused_name:
                text_frame = text1
            elif ".!notebook.!frame2" in focused_name:
                text_frame = text2
            else:
                return

            filepath = filedialog.askopenfilename()
            if filepath != "":
                with open(filepath, "r", encoding="utf-8") as file:
                    text = file.read()
                text_frame.delete("1.0", END)
                text_frame.insert("1.0", text)
        except Exception:
            return

    def save_file_dialog():
        try:
            focused_name = str(main_root.focus_get())
            if ".!notebook.!frame" in focused_name:
                text_frame = text1
            elif ".!notebook.!frame2" in focused_name:
                text_frame = text2
            else:
                return

            filepath = filedialog.asksaveasfilename()
            if filepath != "":
                text = text_frame.get("1.0", END)
                with open(filepath, "w", encoding="utf-8") as file:
                    file.write(text)
        except Exception:
            return

    main_root.option_add("*tearOff", FALSE)

    main_menu = Menu(main_root)

    file_menu = Menu(main_menu)
    file_menu.add_command(label="Открыть", command=open_file_dialog)
    file_menu.add_command(label="Сохранить", command=save_file_dialog)
    file_menu.add_command(label="Выход", command=exit_app)

    help_menu = Menu(main_menu)
    help_menu.add_command(label="О программе", command=o_prog)
    help_menu.add_command(label="Руководство пользователя", command=rukovodstvo)

    main_menu.add_cascade(label="Файл", menu=file_menu)
    main_menu.add_cascade(label="Справка", menu=help_menu)

    main_root.config(menu=main_menu)

    notebook = ttk.Notebook(main_root)
    notebook.pack(expand=True, fill=BOTH, padx=5, pady=5)

    # первая вкладка
    frame1 = Frame(notebook, bg="#CFCFCF")
    frame1.pack(fill=BOTH, expand=TRUE)
    notebook.add(frame1, text="Оценки")

    def selected_student(event):
        name = students.get()
        all_users = [i["fio"] for i in users_select_all()]
        if name in all_users:
            selection["values"] = ["возраст", "телефон", "рост", "оценки"]
            selection.set("")
            text1.delete("1.0", END)

    def selected_selection(event):
        fio_user = students.get()
        field = selection.get()
        text1.delete("1.0", END)
        if fio_user and field:
            ball_rows = users_select_all_ball(fio_user)
            if field == "оценки":
                rezult = {}
                for i in ball_rows:
                    k, v = i["name"], i["result"]
                    rezult.setdefault(k, []).append(v)
                if rezult:
                    text1.insert("1.0", "\n".join(f"{k}: {v}" for k, v in rezult.items()))
            else:
                key_info = [k for k, v in info_user.items() if v == field][0]
                if ball_rows and key_info in ball_rows[0].keys():
                    text1.insert("1.0", str(ball_rows[0][key_info]))
                else:
                    users_rows = [
                        u[key_info]
                        for u in users_select_all()
                        if u["fio"] == fio_user
                    ]
                    if users_rows:
                        text1.insert("1.0", str(users_rows[0]))

    students = ttk.Combobox(frame1, values=[i["fio"] for i in users_select_all()], state="readonly", width=30)
    students.pack(pady=10)
    students.bind("<<ComboboxSelected>>", selected_student)

    selection = ttk.Combobox(frame1, state="readonly", width=30)
    selection.pack(pady=10)
    selection.bind("<<ComboboxSelected>>", selected_selection)

    text1 = Text(frame1, width=50, height=10, bg="white")
    text1.pack(pady=5, padx=10, fill=BOTH, expand=True)

    # вторая вкладка
    frame2 = Frame(notebook, bg="#CFCFCF")
    frame2.pack(fill=BOTH, expand=TRUE)
    notebook.add(frame2, text="Методы")

    def selected_type(event):
        dtype = types_combo.get()
        methods_combo.set("")
        methods_combo["values"] = [i["name"] for i in name_method_select(dtype)]
        text2.delete("1.0", END)

    def selected_method(event):
        method_name = methods_combo.get()
        text2.delete("1.0", END)
        if method_name:
            rows = info_name_method_select(method_name)
            if rows:
                text2.insert("1.0", str(rows[0]["info"]))

    types_combo = ttk.Combobox(frame2, values=[i["name"] for i in type_select_all()], state="readonly", width=30)
    types_combo.pack(pady=10)
    types_combo.bind("<<ComboboxSelected>>", selected_type)

    methods_combo = ttk.Combobox(frame2, state="readonly", width=30)
    methods_combo.pack(pady=10)
    methods_combo.bind("<<ComboboxSelected>>", selected_method)

    text2 = Text(frame2, width=50, height=10, bg="white")
    text2.pack(pady=5, padx=10, fill=BOTH, expand=True)

    def update():
        roles = [i["role"] for i in login_psw_select_one(user)]
        if roles == ["admin"]:
            fio_user = students.get()
            field = selection.get()
            if fio_user and field:
                name_predmet = [i["name"] for i in predmet_select_all()]
                if field == "оценки":
                    s = text1.get("1.0", END).strip()
                    if s != "":
                        delete_ball(fio_user)
                        d = {}
                        for i in s.strip("{} ").split("\n"):
                            if ":" not in i:
                                continue
                            k, v = i.split(":", 1)
                            ball = [j for j in v if j.isdigit()]
                            d[k.strip()] = ball
                        for k, v in d.items():
                            if k not in name_predmet:
                                predmet_insert(k)
                            for b in v:
                                ball_insert(b, k, fio_user)
                else:
                    key_info = [k for k, v in info_user.items() if v == field][0]
                    s = text1.get("1.0", END).strip()
                    update_user_info(key_info, s, fio_user)

            method_name = methods_combo.get()
            if method_name:
                new_info = text2.get("1.0", END)
                update_method(new_info, method_name)
        else:
            messagebox.showwarning(
                "Доступ запрещён",
                "Вы не можете изменять данные, так как не являетесь администратором"
            )

    button_update = Button(main_root, text="Обновить", bg="red", fg="white", width=40, command=update)
    button_update.pack(pady=10)

    return main_root
