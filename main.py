# ライブラリインポート
import json
from pathlib import Path
from CTkMessagebox import CTkMessagebox
from tkinter import filedialog
import customtkinter as ctk

settings_open = open("settings.json", "r",encoding="utf-8")
settings_load = json.load(settings_open)

base_list = settings_load["subjects_list"]
years_list = ["1年", "2年", "3年", "4年"]
semester_list = settings_load["semester_list"]
lecture_count = settings_load["lecture_count"]

subjects = {
    name: [] for name in base_list
}

output_frames = {}

subject_label = []

# エラーメッセージ
def show_error(msg):
    CTkMessagebox(title="エラー",message=msg,icon="cancel")

# フォルダー作成ボタン
def folder_make():
    try:
        pass_name = pass_input.get()
        if pass_name == "":
            raise ValueError("保存先フォルダを選択してください")
        if not any(subjects.values()):
            raise ValueError("フォルダを追加してください")
        if year.get() == "":
            raise ValueError("学年を選択してください")
        if semester.get() == "":
            raise ValueError("学期を選択してください")
        year_semester = year.get() + semester.get()
        show_made()
        for base_name in base_list:
            for subject in subjects[base_name]:
                p = Path(pass_name) / base_name / year_semester / subject
                p.mkdir(parents=True,exist_ok=True)
                if kadai.get() == 1:
                    p = Path(pass_name) / base_name / year_semester / subject / "課題"
                    p.mkdir(parents=True, exist_ok=True)
                    if kougi.get() == 1:
                        for kougi_folder in range(15):
                            kougi_pass = f"第{kougi_folder+1}講"
                            p = Path(pass_name) / base_name / year_semester / subject / "課題" / kougi_pass
                            p.mkdir(parents=True, exist_ok=True)
                if siryou.get() == 1:
                    p = Path(pass_name) / base_name / year_semester / subject / "授業資料"
                    p.mkdir(parents=True, exist_ok=True)
                    if kougi.get() == 1:
                        for kougi_folder in range(15):
                            kougi_pass = f"第{kougi_folder+1}講"
                            p = Path(pass_name) / base_name / year_semester / subject / "授業資料" / kougi_pass
                            p.mkdir(parents=True, exist_ok=True)
                if kadai.get() == 0 and siryou.get() == 0 and kougi.get() == 1:
                    for kougi_folder in range(lecture_count):
                        kougi_pass = f"第{kougi_folder+1}講"
                        p = Path(pass_name) / base_name / year_semester / subject / kougi_pass
                        p.mkdir(parents=True, exist_ok=True)
        reset()
    except Exception as e:
        show_error(str(e))
    

# 参照ボタン
def cf():
    folder = filedialog.askdirectory()
    pass_input.delete(0, "end")
    pass_input.insert(0, folder)

# 追加ボタン
def add():
    try:
        add_base = base.get()
        if add_base == "":
            raise ValueError("科目群を選択してください")
        add_folder_name = folder_input.get("1.0", "end-1c").split()
        if len(add_folder_name) == 0:
            raise ValueError("フォルダ名を入力してください")
        show_add()
        for name in add_folder_name:
            if name not in subjects[add_base]:
                row = len(output_frames[add_base].winfo_children())
                subjects[add_base].append(name)
                name = ctk.CTkLabel(output_frames[add_base], text="・"+name, font=df_font)
                subject_label.append(name)
                if row <= 3:
                    name.grid(row=row, padx=25, pady=0,sticky="w")
                else:
                    name.grid(row=row-3,column=1, padx=25, pady=0,sticky="w")
        folder_input.delete("1.0", "end")
    except Exception as e:
        show_error(str(e))

# リセット
def reset():
    folder_input.delete("1.0", "end")
    for name in subject_label:
        name.destroy()
    subject_label.clear()
    for key in subjects:
        subjects[key].clear()
    kadai.deselect()
    siryou.deselect()
    kougi.deselect()

# settings_window
def open_settings():
    settings_window = ctk.CTkToplevel(app)
    settings_window.title("設定")
    settings_window.geometry("800x600")

# 基本設定
app = ctk.CTk()
app.title("AutoMaker")
app.geometry("1200x800")
ctk.set_default_color_theme("blue")
ctk.set_appearance_mode("system")
df_font = ctk.CTkFont(family="Yu Gothic UI", size=16)
main_frame_color = ("#d9d9d9","#383838")
#app.resizable(False, False)

app.grid_columnconfigure(0, weight=0)
app.grid_columnconfigure(1, weight=0)
app.grid_columnconfigure(2,weight=1)
app.grid_rowconfigure(0, weight=0)
app.grid_rowconfigure(1, weight=0)
app.grid_rowconfigure(2,weight=1)

# フレーム
pass_frame = ctk.CTkFrame(app,fg_color=main_frame_color)
pass_frame.grid(row=1, column=0, columnspan=3, padx=50, pady=10, sticky="nswe")
pass_frame.grid_columnconfigure(0, weight=1)
pass_frame.grid_rowconfigure(0, weight=1)

settings_frame = ctk.CTkFrame(app, fg_color=main_frame_color)
settings_frame.grid(row=2,column=0,padx=(50,10),pady=(10,50), sticky="news")
settings_frame.grid_columnconfigure(0, weight=1)

input_frame = ctk.CTkFrame(app, fg_color=main_frame_color)
input_frame.grid(row=2,column=1,padx=10,pady=(10,50),sticky="news")
input_frame.grid_columnconfigure(0,weight=1)
input_frame.grid_rowconfigure(0, weight=0)
input_frame.grid_rowconfigure(1, weight=1)
input_frame.grid_rowconfigure(2, weight=0)

output_frame = ctk.CTkFrame(app, fg_color=main_frame_color)
output_frame.grid(row=2,column=2,padx=(10,50),pady=(10,50),sticky="news")
output_frame.grid_rowconfigure(0, weight=1)
output_frame.grid_rowconfigure(1, weight=0)
output_frame.grid_columnconfigure(0, weight=1)

frame_frame = ctk.CTkFrame(output_frame, fg_color="transparent")
frame_frame.grid(row=0, column=0, sticky="nsew")
frame_frame.grid_rowconfigure(0, weight=1)
frame_frame.grid_rowconfigure(1, weight=1)
frame_frame.grid_rowconfigure(2, weight=1)
frame_frame.grid_rowconfigure(3, weight=1)
frame_frame.grid_columnconfigure(0, weight=1)
if len(base_list)>=4:
    frame_frame.grid_columnconfigure(1,weight=1)


base_frame = ctk.CTkFrame(settings_frame, fg_color="transparent")
base_frame.grid(row=0,column=0,padx=10, pady=(10,0), sticky="news")
base_frame.grid_columnconfigure(0, weight=1)

year_frame = ctk.CTkFrame(settings_frame, fg_color="transparent")
year_frame.grid(row=1, column=0, padx=10, pady=0, sticky="news")
year_frame.grid_columnconfigure(0, weight=1)

semester_frame = ctk.CTkFrame(settings_frame, fg_color="transparent")
semester_frame.grid(row=2, column=0, padx=10, pady=(0,10),sticky="news")
semester_frame.grid_columnconfigure(0, weight=1)

# 追加科目
for i, output_frame_name in enumerate(base_list):
    frame = ctk.CTkFrame(frame_frame, fg_color=("#BEBEBE","#2F2F2F"))
    if len(base_list) <= 4:
        frame.grid(row=i,column=0,padx=10,pady=10,sticky="nsew")
    else:
        if i <= 3:
            frame.grid(row=i, column=0,padx=(10, 5),pady=10,sticky="nsew")
        else:
            frame.grid(row=i-4, column=1, padx=(5, 10), pady=10,sticky="nsew")
    output_frames[output_frame_name] = frame
    frame.grid_columnconfigure(0, weight=1)
    frame.grid_columnconfigure(1, weight=1)
    frame.grid_propagate(False)


for title_name in base_list:
    label = ctk.CTkLabel(output_frames[title_name], text=title_name,font=df_font)
    label.grid(row=0,column=0,padx=10, sticky="w")

# メッセージボックス
def show_add():
    CTkMessagebox(title="", message="追加しました", icon="check", option_1="閉じる")

def show_made():
    CTkMessagebox(title="", message="作成成功", icon="check", option_1="閉じる")


# フォルダパスの指定
pass_input = ctk.CTkEntry(pass_frame, placeholder_text="保存先フォルダを選択",font=df_font)
pass_input.grid(row=1, column=0, padx=10, pady=(0,10), sticky="we")

# 参照ボタン
cf_button = ctk.CTkButton(pass_frame, text="参照",font=df_font, command=cf)
cf_button.grid(row=1,column=1,padx=10,pady=10)

# 新しく作るフォルダ名
folder_input= ctk.CTkTextbox(input_frame)
folder_input.grid(row=1,column=0, padx=10, pady=(0,10),sticky="nsew")

# 作成ボタン
make_button = ctk.CTkButton(output_frame, text="作成",font=df_font, command=folder_make)
make_button.grid(row=1,column=0, padx=10, pady=10, sticky="s")

# 追加ボタン
add_button = ctk.CTkButton(input_frame, text="追加",font=df_font,command=add)
add_button.grid(row=2, padx=10, pady=10)

# 説明メッセージ
title = ctk.CTkLabel(app, text="大学授業フォルダ管理ツール",font=df_font)
title.grid(row=0, column=0, columnspan=3, padx=10, pady=10)

pass_message = ctk.CTkLabel(pass_frame, text="フォルダを選択",font=df_font)
pass_message.grid(row=0,column=0,padx=10,pady=(10,0))

base_message = ctk.CTkLabel(base_frame, text="科目群を選択",font=df_font)
base_message.grid(row=0, column=0,padx=10, pady=(10,0))

year_message = ctk.CTkLabel(year_frame, text="学年を選択",font=df_font)
year_message.grid(row=0, column=0,padx=10, pady=(10, 0))

semester_message = ctk.CTkLabel(semester_frame, text="学期を選択",font=df_font)
semester_message.grid(row=0,column=0,padx=10,pady=(10,0))

folder_message = ctk.CTkLabel(input_frame, text="科目名を入力", font=df_font)
folder_message.grid(row=0,column=0,padx=10,pady=(10,0))

# 郡選択ボックス
base = ctk.CTkComboBox(base_frame, values=base_list,font=df_font)
base.set("")
base.grid(row=1, column=0, padx=10,pady=(0,10),sticky="ew")

# 回生選択ボックス
year = ctk.CTkComboBox(year_frame, values=years_list)
year.set("")
year.grid(row=1, column=0, padx=10, pady=(0,10),sticky="ew")

# 学期選択ボックス
semester = ctk.CTkComboBox(semester_frame, values=semester_list,font=df_font)
semester.set("")
semester.grid(row=1, column=0, padx=10, pady=(0,10),sticky="ew")

# チェックボックス
kadai = ctk.CTkCheckBox(settings_frame, text="課題フォルダの作成",font=df_font)
kadai.grid(row=4, padx=10, pady=10, sticky="w")

siryou = ctk.CTkCheckBox(settings_frame, text="授業資料フォルダの作成",font=df_font)
siryou.grid(row=5, padx=10, pady=10, sticky="w")

kougi = ctk.CTkCheckBox(settings_frame, text="講義フォルダの作成", font=df_font)
kougi.grid(row=6, padx=10, pady=10, sticky="w")

# 設定ボタン
settings_button = ctk.CTkButton(settings_frame, text="設定", font=df_font, command=open_settings)
settings_button.grid(row=7,padx=10,pady=10,sticky="s")

# 実行
app.mainloop()