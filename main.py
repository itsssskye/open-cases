import customtkinter as ctk

# === App setup ===
ctk.set_appearance_mode("dark")  # can be "light" or "dark"
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Open Cases")

# make window fill screen
screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()
app.geometry(f"{screen_width}x{screen_height}")

# main full-window frame
main_frame = ctk.CTkFrame(app, fg_color="transparent")
main_frame.pack(fill="both", expand=True)

# === center container ===
center_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
center_frame.pack(expand=True)

title = ctk.CTkLabel(
    center_frame,
    text="OPEN CASES",
    font=("Open Sans", 60, "bold")
)
title.pack(pady=(0, 40))

# button font style
button_font = ("Montserrat", 22, "bold")

# === utility: clear buttons for scene switching ===
def clear_scene():
    for widget in center_frame.winfo_children():
        if widget != title:
            widget.pack_forget()

# === SCENES ===

def open_main_menu():
    clear_scene()
    title.configure(text="OPEN CASES")
    start_button.pack(pady=(0, 15))
    settings_button.pack(pady=(0, 15))
    quit_button.pack(pady=(0, 15))

# → Start Menu
def open_start_menu():
    clear_scene()
    title.configure(text="OPEN CASES")
    play_button.pack(pady=(0, 15))
    levels_button.pack(pady=(0, 15))
    back_to_main_button.pack(pady=(0, 15))

# → Settings
def open_settings():
    clear_scene()
    title.configure(text="SETTINGS")
    settings_label = ctk.CTkLabel(
        center_frame,
        text="(settings coming soon...)",
        font=("Montserrat", 24)
    )
    settings_label.pack(pady=(0, 40))
    back_to_main_button.pack(pady=(0, 15))

def open_levels_menu():
    clear_scene()
    title.configure(text="LEVELS")
    levels_label = ctk.CTkLabel(
        center_frame,
        text="(levels coming soon...)",
        font=("Montserrat", 24)
    )
    levels_label.pack(pady=(0, 40))
    back_to_start_button.pack(pady=(0, 15))

# → Play Scene
def open_play_scene():
    clear_scene()
    title.configure(text="Loading case...")
    # soon: import game.py and show actual case gameplay scene

def quit_game():
    app.destroy()

# === BUTTONS ===
start_button = ctk.CTkButton(center_frame, text="START", command=open_start_menu,
    width=220, height=60, font=button_font)
settings_button = ctk.CTkButton(center_frame, text="SETTINGS", command=open_settings,
    width=220, height=60, font=button_font)
quit_button = ctk.CTkButton(center_frame, text="QUIT", command=quit_game,
    width=220, height=60, font=button_font)

play_button = ctk.CTkButton(center_frame, text="PLAY", command=open_play_scene,
    width=220, height=60, font=button_font)
levels_button = ctk.CTkButton(center_frame, text="LEVELS", command=open_levels_menu,
    width=220, height=60, font=button_font)

# separate back buttons for clarity
back_to_main_button = ctk.CTkButton(center_frame, text="BACK", command=open_main_menu,
    width=220, height=60, font=button_font)
back_to_start_button = ctk.CTkButton(center_frame, text="BACK", command=open_start_menu,
    width=220, height=60, font=button_font)

# === INITIAL SCENE ===
open_main_menu()

app.mainloop()