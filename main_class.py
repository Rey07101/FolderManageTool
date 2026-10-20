# import libraries
import json
from tkinter import filedialog
from pathlib import Path
from CTkMessagebox import CTkMessagebox
import customtkinter as ctk

# open settings.json
with open("settings.json", "r", encoding="utf-8") as f:
    settings_json_load = json.load(f)

# load lists
base_list = settings_json_load["subjects_list"]
years_list = ["1年", "2年", "3年", "4年"]
semester_list = settings_json_load["semester_list"]
lecture_count = settings_json_load["lecture_count"]


# global values
MAIN_FRAME_COLOUR = ("#d9d9d9","#383838")
FONT_FAMILY = "Yu Gothic UI"
FONT_SIZE = 16

# main window
class Main(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("AutoMaker")
        self.geometry("1200x800")
        self.DEFAULT_FONT = ctk.CTkFont(family=FONT_FAMILY, size=FONT_SIZE)

        # grid_configure
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=1)

        # frames
        # pass frame
        self.pass_frame = ctk.CTkFrame(self, fg_color=MAIN_FRAME_COLOUR)
        self.pass_frame.grid(row=1, column=0, columnspan=3, padx=50, pady=10, sticky="nswe")
        self.pass_frame.grid_rowconfigure(0, weight=1)
        self.pass_frame.grid_columnconfigure(0, weight=1)

        # settings frame
        self.settings_frame = ctk.CTkFrame(self, fg_color=MAIN_FRAME_COLOUR)
        self.settings_frame.grid(row=2, column=0, padx=(50,10), pady=(10, 50), sticky="nsew")
        self.settings_frame.grid_rowconfigure(0, weight=0)
        self.settings_frame.grid_rowconfigure(1, weight=0)
        self.settings_frame.grid_rowconfigure(2, weight=0)
        self.settings_frame.grid_rowconfigure(7, weight=1)
        self.settings_frame.grid_columnconfigure(0, weight=1)

        # input frame
        self.input_frame = ctk.CTkFrame(self, fg_color=MAIN_FRAME_COLOUR)
        self.input_frame.grid(row=2, column=1, padx=10, pady=(10, 50), sticky="nsew")
        self.input_frame.grid_rowconfigure(0, weight=0)
        self.input_frame.grid_rowconfigure(1, weight=1)
        self.input_frame.grid_rowconfigure(2, weight=0)
        self.input_frame.grid_columnconfigure(0, weight=1)

        # output frame
        self.output_frame = ctk.CTkFrame(self, fg_color=MAIN_FRAME_COLOUR)
        self.output_frame.grid(row=2, column=2, padx=(10, 50), pady=(10, 50), sticky="nsew")
        self.output_frame.grid_rowconfigure(0, weight=1)
        self.output_frame.grid_rowconfigure(1, weight=1)
        self.output_frame.grid_rowconfigure(2, weight=1)
        self.output_frame.grid_rowconfigure(3, weight=1)
        self.output_frame.grid_columnconfigure(0, weight=1)
        self.output_frame.grid_columnconfigure(1, weight=1)

        # base
        self.base_frame = ctk.CTkFrame(self.settings_frame, fg_color="transparent")
        self.base_frame.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="nsew")
        self.base_frame.grid_columnconfigure(0, weight=1)
        
        # year
        self.year_frame = ctk.CTkFrame(self.settings_frame, fg_color="transparent")
        self.year_frame.grid(row=1, column=0, padx=10, pady=0, sticky="nsew")
        self.year_frame.grid_columnconfigure(0, weight=1)
        
        # semester
        self.semester_frame = ctk.CTkFrame(self.settings_frame, fg_color="transparent")
        self.semester_frame.grid(row=2, column=0, padx=10, pady=(0, 10), sticky="nsew")
        self.semester_frame.grid_columnconfigure(0, weight=1)

        # subjects frame
        for i, self.subjects_frame_name in enumerate(base_list):
            self.subject_frame = ctk.CTkFrame(self.output_frame, fg_color=("#BEBEBE","#2F2F2F"))
            if len(base_list) <= 4:
                self.subject_frame.grid(row=i, column=0, padx=10, pady=10, sticky="nsew")
            else:
                if i <= 3:
                    self.subject_frame.grid(row=i, column=0, padx=(10, 5), pady=10, sticky="nsew")
                else:
                    self.subject_frame.grid(row=i-4, column=1, padx=(5, 10), pady=10, sticky="nsew")
            self.subject_frame.grid_columnconfigure(0, weight=1)
            self.subject_frame.grid_columnconfigure(1, weight=1)
            self.subject_frame.grid_propagate(False)


        # buttons
        # cf
        self.cf_button = ctk.CTkButton(self.pass_frame, text="参照", font=self.DEFAULT_FONT, command="")
        self.cf_button.grid(row=1, column=1, padx=10, pady=10)

        # add
        self.add_button = ctk.CTkButton(self.input_frame, text="追加", font=self.DEFAULT_FONT, command="")
        self.add_button.grid(row=2, column=0, padx=10, pady=10)

        # make
        self.make_button = ctk.CTkButton(self.output_frame, text="作成", font=self.DEFAULT_FONT, command="")
        self.make_button.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

        # setting
        self.setting_button = ctk.CTkButton(self.settings_frame, text="設定", font=self.DEFAULT_FONT, command=self.open_setting)
        self.setting_button.grid(row=7, padx=10, pady=10, sticky="s")


        # checkbox
        # kadai
        self.kadai = self.create_checkbox(4, "課題フォルダの作成")

        # siryou
        self.siryou = self.create_checkbox(5, "授業フォルダの作成")

        # kougi
        self.kougi = self.create_checkbox(6, "講義フォルダの作成")


        # combobox
        # base
        self.base = self.create_combobox(self.base_frame, base_list)

        # year
        self.year = self.create_combobox(self.year_frame, years_list)

        # semester
        self.semster = self.create_combobox(self.semester_frame, semester_list)



        # entry
        self.pass_input = ctk.CTkEntry(self.pass_frame, placeholder_text="保存先フォルダ", font=ctk.CTkFont(family=FONT_FAMILY, size=FONT_SIZE))
        self.pass_input.grid(row=1, column=0, padx=10, pady=10, sticky="we")



        # textbox
        self.folder_input = ctk.CTkTextbox(self.input_frame)
        self.folder_input.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")


        # labels
        # title
        self.title_label = ctk.CTkLabel(self, text="大学授業フォルダ管理ツール", font=self.DEFAULT_FONT)
        self.title_label.grid(row=0, column=0, columnspan=3 ,padx=10, pady=10)

        # pass
        self.pass_message = ctk.CTkLabel(self.pass_frame, text="フォルダを選択", font=self.DEFAULT_FONT)
        self.pass_message.grid(row=0, column=0, padx=10, pady=(10, 0))

        # folder
        self.folder_message = ctk.CTkLabel(self.input_frame, text="科目名を入力", font=self.DEFAULT_FONT)
        self.folder_message.grid(row=0, column=0, padx=10, pady=(10, 0))

        # base
        self.base_message = ctk.CTkLabel(self.base_frame, text="科目群を選択", font=self.DEFAULT_FONT)
        self.base_message.grid(row=0, column=0, padx=10, pady=(10, 0))

        # year
        self.year_message = ctk.CTkLabel(self.year_frame, text="学年を選択", font=self.DEFAULT_FONT)
        self.year_message.grid(row=0, column=0, padx=10, pady=(10, 0))

        # semester
        self.semester_message = ctk.CTkLabel(self.semester_frame, text="学期を選択", font=self.DEFAULT_FONT)
        self.semester_message.grid(row=0, column=0, padx=10, pady=(10, 0))


        

    # create checkbox
    def create_checkbox(self, row, text):
        checkbox = ctk.CTkCheckBox(self.settings_frame, text=text, font=self.DEFAULT_FONT)
        checkbox.grid(row=row, padx=10, pady=10, sticky="w")

        return checkbox

    # create combobox
    def create_combobox(self, frame, list):
        combobox = ctk.CTkComboBox(frame, values=list, font=self.DEFAULT_FONT)
        combobox.set("")
        combobox.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="ew")

        return combobox

    # open setting
    def open_setting(self):
        Settings()






# general settings
ctk.set_default_color_theme("blue") #テーマ
ctk.set_appearance_mode("system")

# setting window
class Settings(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()

        self.geometry("800x600")

if __name__ == "__main__":
    main_window = Main()
    main_window.mainloop()