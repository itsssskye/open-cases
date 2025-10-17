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
# make layout scale dynamically
app.grid_rowconfigure(0, weight=1)
app.grid_columnconfigure(0, weight=1)
# frame for content
main_frame = ctk.CTkFrame(app, fg_color="transparent")
main_frame.grid(row=0, column=0, sticky="nsew")
# center title
main_frame.grid_columnconfigure(0, weight=1)

title = ctk.CTkLabel(
    main_frame,
    text="OPEN CASES",
    font=("Open Sans", 60, "bold")
)
title.grid(row=0, column=0, sticky="n", pady=(120, 40))

app.mainloop()