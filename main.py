# import libraries
import json
from tkinter import filedialog
from pathlib import Path
from CTkMessagebox import CTkMessagebox
import customtkinter as ctk

# pass
SETTINGS_PATH = Path(__file__).parent / "settings.json"

# open settings.json
with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
    settings_json_load = json.load(f)

# load lists
base_list = settings_json_load["lists"]["subjects_list"]
years_list = ["1年", "2年", "3年", "4年"]
semester_list = settings_json_load["lists"]["semester_list"]
lecture_count = settings_json_load["lists"]["lecture_count"]

subjects = {
    name: [] for name in base_list
}

subject_frames_list = {}

subject_label = []

# custom theme
if settings_json_load["themes"]["theme"] == "同志社":
    CUSTOM_THEME_PATH = Path(__file__).parent / "custom_theme" / "Doshisha_theme.json"
    SET_APPEARANCE = "system"
if settings_json_load["themes"]["theme"] == "ダーク":
    CUSTOM_THEME_PATH = Path(__file__).parent / "custom_theme" / "custom_theme.json"
    SET_APPEARANCE = "dark"
if settings_json_load["themes"]["theme"] == "ライト":
    CUSTOM_THEME_PATH = Path(__file__).parent / "custom_theme" / "custom_theme.json"
    SET_APPEARANCE = "light"


# language
if settings_json_load["language"] == "日本語":
    LANGUAGE_PATH = Path(__file__).parent / "languages" / "japanese.json"
else:
    LANGUAGE_PATH = Path(__file__).parent / "languages" / "english.json"


# open language json file
with open(LANGUAGE_PATH, "r", encoding="utf-8") as f:
    language_json_load = json.load(f)



# global values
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
        self.pass_frame = ctk.CTkFrame(self)
        self.pass_frame.grid(row=1, column=0, columnspan=3, padx=50, pady=10, sticky="nswe")
        self.pass_frame.grid_rowconfigure(0, weight=1)
        self.pass_frame.grid_columnconfigure(0, weight=1)

        # settings frame
        self.settings_frame = ctk.CTkFrame(self)
        self.settings_frame.grid(row=2, column=0, padx=(50,10), pady=(10, 50), sticky="nsew")
        self.settings_frame.grid_rowconfigure(0, weight=0)
        self.settings_frame.grid_rowconfigure(1, weight=0)
        self.settings_frame.grid_rowconfigure(2, weight=0)
        self.settings_frame.grid_rowconfigure(7, weight=1)
        self.settings_frame.grid_columnconfigure(0, weight=1)

        # input frame
        self.input_frame = ctk.CTkFrame(self)
        self.input_frame.grid(row=2, column=1, padx=10, pady=(10, 50), sticky="nsew")
        self.input_frame.grid_rowconfigure(0, weight=0)
        self.input_frame.grid_rowconfigure(1, weight=1)
        self.input_frame.grid_rowconfigure(2, weight=0)
        self.input_frame.grid_columnconfigure(0, weight=1)

        # output frame
        self.output_frame = ctk.CTkFrame(self)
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
        for i, subjects_frame_name in enumerate(base_list):
            self.subject_frame = ctk.CTkFrame(self.output_frame, fg_color=("#BEBEBE","#2F2F2F"))
            if len(base_list) <= 4:
                self.subject_frame.grid(row=i, column=0, padx=10, pady=5, sticky="nsew")
            else:
                if i <= 3:
                    self.subject_frame.grid(row=i, column=0, padx=(10, 5), pady=5, sticky="nsew")
                else:
                    self.subject_frame.grid(row=i-4, column=1, padx=(5, 10), pady=5, sticky="nsew")
            subject_frames_list[subjects_frame_name] = self.subject_frame
            self.subject_frame.grid_columnconfigure(0, weight=1)
            self.subject_frame.grid_columnconfigure(1, weight=1)
            self.subject_frame.grid_propagate(False)


        # buttons
        # cf
        self.cf_button = ctk.CTkButton(self.pass_frame, text=language_json_load["button"]["cf"], corner_radius = 20, font=self.DEFAULT_FONT, command=self.cf)
        self.cf_button.grid(row=1, column=1, padx=10, pady=10)

        # add
        self.add_button = ctk.CTkButton(self.input_frame, text=language_json_load["button"]["add"], corner_radius = 20, font=self.DEFAULT_FONT, command=self.add)
        self.add_button.grid(row=2, column=0, padx=10, pady=10)

        # make
        self.make_button = ctk.CTkButton(self.output_frame, text=language_json_load["button"]["make"], corner_radius = 20, font=self.DEFAULT_FONT, command=self.folder_make)
        self.make_button.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

        # setting
        self.setting_button = ctk.CTkButton(self.settings_frame, text=language_json_load["button"]["setting"], corner_radius = 20, font=self.DEFAULT_FONT, command=self.open_setting)
        self.setting_button.grid(row=7, padx=10, pady=10, sticky="s")


        # checkbox
        # kadai
        self.kadai = self.create_checkbox(4, language_json_load["checkbox"]["kadai"])

        # siryou
        self.siryou = self.create_checkbox(5, language_json_load["checkbox"]["siryou"])

        # kougi
        self.kougi = self.create_checkbox(6, language_json_load["checkbox"]["kougi"])


        # combobox
        # base
        self.base = self.create_combobox(self.base_frame, base_list)

        # year
        self.year = self.create_combobox(self.year_frame, years_list)

        # semester
        self.semester = self.create_combobox(self.semester_frame, semester_list)


        # entry
        self.pass_input = ctk.CTkEntry(self.pass_frame, placeholder_text=language_json_load["entry"]["pass_input"], font=ctk.CTkFont(family=FONT_FAMILY, size=FONT_SIZE))
        self.pass_input.grid(row=1, column=0, padx=10, pady=10, sticky="we")


        # textbox
        self.folder_input = ctk.CTkTextbox(self.input_frame)
        self.folder_input.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")


        # labels
        # title
        self.title_label = ctk.CTkLabel(self, text=language_json_load["label"]["title"], font=self.DEFAULT_FONT)
        self.title_label.grid(row=0, column=0, columnspan=3 ,padx=10, pady=10)

        # pass
        self.pass_message = ctk.CTkLabel(self.pass_frame, text=language_json_load["label"]["pass"], font=self.DEFAULT_FONT)
        self.pass_message.grid(row=0, column=0, padx=10, pady=(10, 0))

        # folder
        self.folder_message = ctk.CTkLabel(self.input_frame, text=language_json_load["label"]["folder"], font=self.DEFAULT_FONT)
        self.folder_message.grid(row=0, column=0, padx=10, pady=(10, 0))

        # base
        self.base_message = ctk.CTkLabel(self.base_frame, text=language_json_load["label"]["base"], font=self.DEFAULT_FONT)
        self.base_message.grid(row=0, column=0, padx=10, pady=(10, 0))

        # year
        self.year_message = ctk.CTkLabel(self.year_frame, text=language_json_load["label"]["year"], font=self.DEFAULT_FONT)
        self.year_message.grid(row=0, column=0, padx=10, pady=(10, 0))

        # semester
        self.semester_message = ctk.CTkLabel(self.semester_frame, text=language_json_load["label"]["semester"], font=self.DEFAULT_FONT)
        self.semester_message.grid(row=0, column=0, padx=10, pady=(10, 0))

        # subjects labels
        for title_name in base_list:
            self.label = ctk.CTkLabel(subject_frames_list[title_name], text="・"+title_name, font=self.DEFAULT_FONT)
            self.label.grid(row=0, column=0, padx=10, pady=(10,0), sticky="w")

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

    # cf button command
    def cf(self):
        self.folder = filedialog.askdirectory()
        self.pass_input.delete(0, "end")
        self.pass_input.insert(0, self.folder)

    # messagebox
    # show error
    def show_error(self, msg):
        CTkMessagebox(title=language_json_load["message"]["error"], message=msg, icon="cancel")

    # add message box
    def show_add(self):
        CTkMessagebox(title="", message=language_json_load["message"]["add"], icon="check", option_1=language_json_load["message"]["option"])

    # made message box
    def show_made(self):
        CTkMessagebox(title="", message=language_json_load["message"]["made"], icon="check", option_1=language_json_load["message"]["option"])

    # reset
    def reset(self):
        self.folder_input.delete("1.0", "end")
        for name in subject_label:
            name.destroy()
        subject_label.clear()
        for key in subjects:
            subjects[key].clear()
        self.kadai.deselect()
        self.siryou.deselect()
        self.kougi.deselect()


    # folder make button command
    def folder_make(self):
        try:
            self.pass_name = self.pass_input.get()
            if self.pass_name == "":
                raise ValueError(language_json_load["error"]["pass_name"])
            if not any(subjects.values()):
                raise ValueError(language_json_load["error"]["subjects"])
            if self.year.get() == "":
                raise ValueError(language_json_load["error"]["year"])
            if self.semester.get() == "":
                raise ValueError(language_json_load["error"]["semester"])
            self.year_semester = self.year.get() + self.semester.get()
            for base_name in base_list:
                for subject in subjects[base_name]:
                    p = Path(self.pass_name) / base_name / self.year_semester /subject
                    p.mkdir(parents=True, exist_ok=True)
                    if self.kadai.get() == 1:
                        p = Path(self.pass_name) / base_name / self.year_semester / subject / language_json_load["pass"]["kadai"]
                        p.mkdir(parents=True, exist_ok=True)
                        if self.kougi.get() == 1:
                            for kougi_folder in range(lecture_count):
                                kougi_pass = language_json_load['pass']['kougi'].format(number = kougi_folder + 1)
                                p = Path(self.pass_name) / base_name / self.year_semester / subject / language_json_load["pass"]["kadai"] / kougi_pass
                                p.mkdir(parents=True, exist_ok=True)
                    if self.siryou.get() == 1:
                        p = Path(self.pass_name) / base_name / self.year_semester / subject / language_json_load["pass"]["siryou"]
                        p.mkdir(parents=True, exist_ok=True)
                        if self.kougi.get() == 1:
                            for kougi_folder in range(lecture_count):
                                kougi_pass = language_json_load['pass']['kougi'].format(number = kougi_folder + 1)
                                p = Path(self.pass_name) / base_name / self.year_semester / subject / language_json_load["pass"]["siryou"] / kougi_pass
                                p.mkdir(parents=True, exist_ok=True)
            self.show_made()
            self.reset()
        except Exception as e:
            self.show_error(str(e))

    # add button command
    def add(self):
        try:
            self.add_base = self.base.get()
            if self.add_base == "":
                raise ValueError(language_json_load["error"]["add_base"])
            self.add_folder_name = self.folder_input.get("1.0", "end-1c").split()
            if len(self.add_folder_name) == 0:
                raise ValueError(language_json_load["error"]["add_folder"])
            for name in self.add_folder_name:
                if name not in subjects[self.add_base]:
                    self.row = len(subject_frames_list[self.add_base].winfo_children())
                    subjects[self.add_base].append(name)
                    name = ctk.CTkLabel(subject_frames_list[self.add_base], text="・"+name, font=self.DEFAULT_FONT)
                    subject_label.append(name)
                    if self.row <= 3:
                        name.grid(row=self.row, padx=25, pady=0, sticky="w")
                    else:
                        name.grid(row=self.row-3, column=1, padx=25, pady=0, sticky="w")
            self.folder_input.delete("1.0", "end")
            self.show_add()
        except Exception as e:
            self.show_error(str(e))



# general settings
ctk.set_default_color_theme(CUSTOM_THEME_PATH) #テーマ
ctk.set_appearance_mode(SET_APPEARANCE)


# setting window
class Settings(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()

        self.geometry("800x600")
        self.title("settings")
        self.DEFAULT_FONT = ctk.CTkFont(family=FONT_FAMILY, size=FONT_SIZE)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)



        # frames
        # left frame
        self.left_frame = ctk.CTkFrame(self)
        self.left_frame.grid(row=0, column=0, rowspan=2, padx=(10,5), pady=10, sticky="nsw")
        self.left_frame.grid_rowconfigure(0, weight=0)
        self.left_frame.grid_columnconfigure(0, weight=0)

        # right frame
        # general frame
        self.general_setting_frame = ctk.CTkFrame(self)
        self.general_setting_frame.grid_rowconfigure(0,weight=0)
        self.general_setting_frame.grid_columnconfigure(0,weight=0)
        self.general_setting_frame.grid_columnconfigure(1,weight=0)

        # subject frame
        self.subject_setting_frame = ctk.CTkFrame(self)

        self.now_frame = self.general_setting_frame

        # buttons
        # save button
        self.save_button = ctk.CTkButton(self, text="保存", font=self.DEFAULT_FONT, command=self.change_settings)
        self.save_button.grid(row=1, column=1, padx=10, pady=(5,10))

        # general settings
        self.general_setting_button = ctk.CTkButton(self.left_frame, text="全般", font=self.DEFAULT_FONT, corner_radius=0, fg_color="transparent", text_color="white", command=self.general_button_action)
        self.general_setting_button.grid(row=0, column=0, padx=10, pady=10)


        # theme settings
        self.theme_combobox = ctk.CTkComboBox(self.general_setting_frame, values=["同志社", "ダーク", "ライト"], font=self.DEFAULT_FONT)
        self.theme_combobox.set(settings_json_load["themes"]["theme"])
        self.theme_combobox.grid(row=0, column=1, padx=10, pady=10, sticky="e")

        self.theme_label = ctk.CTkLabel(self.general_setting_frame, text="テーマ")
        self.theme_label.grid(row=0, column=0, padx=10, pady=10)


        # language settings
        self.language_combobox = ctk.CTkComboBox(self.general_setting_frame, values=["日本語", "English"], font=self.DEFAULT_FONT)
        self.language_combobox.set(settings_json_load["language"])
        self.language_combobox.grid(row=1, column=0, padx=10, pady=10)


        # subject settings
        self.subject_setting_button = ctk.CTkButton(self.left_frame, text="科目", font=self.DEFAULT_FONT, corner_radius=0, fg_color="transparent", text_color="white", command=self.subject_button_action)
        self.subject_setting_button.grid(row=1, column=0, padx=10, pady=10)

    # button action
    # general button action
    def general_button_action(self):
        self.now_frame.grid_remove()
        self.general_setting_frame.grid(row=0, column=1, padx=(5,10), pady=10, sticky="nsew")
        self.now_frame = self.general_setting_frame

    # subject button action
    def subject_button_action(self):
        self.now_frame.grid_remove()
        self.subject_setting_frame.grid(row=0, column=1, padx=(5,10), pady=10, sticky="nsew")
        self.now_frame = self.subject_setting_frame



    def change_theme(self):
        settings_json_load["themes"]["theme"] = self.theme_combobox.get()
        with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
            json.dump(settings_json_load, f, ensure_ascii=False, indent=4)

    def change_language(self):
        settings_json_load["language"] = self.language_combobox.get()
        with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
            json.dump(settings_json_load, f, ensure_ascii=False, indent=4)


    def change_settings(self):
        self.change_theme()
        self.change_language()
        

if __name__ == "__main__":
    main_window = Main()
    main_window.mainloop()