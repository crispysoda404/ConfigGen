import json
import tkinter as tk
from tkinter import messagebox, filedialog

extra_settings = {}
setting_rows = []

PRESETS = {
    "App / Server": {
        "app_name": ("MyApp", "string"),
        "version": ("1.0.0", "string"),
        "author": ("", "string"),
        "debug": ("false", "bool"),
        "port": ("8080", "int")
    },
    "Blank": {}
}

def save_config():
    config = {}

    for key_entry, value_entry, type_var in setting_rows:
        key = key_entry.get().strip()
        raw = value_entry.get()
        t = type_var.get()

        if not key:
            continue

        try:
            if t == "int":
                config[key] = int(raw)
            elif t == "bool":
                config[key] = raw.lower() in ("true", "1", "yes", "on")
            else: 
                config[key] = raw
        except ValueError:
            messagebox.showerror(
                "Error",
                f"Invalid value for '{key}' (expected {t})"
            )
            return

    filename = filedialog.asksaveasfilename(
        defaultextension=".json",
        filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
        initialfile="config.json"
    )

    if filename:
        with open(filename, "w") as f:
            json.dump(config, f, indent=4)
        messagebox.showinfo("Success", f"Configuration saved to {filename}")

def add_setting():
    row = tk.Frame(scrollable_frame)
    row.pack(fill="x", pady=2)

    key_entry = tk.Entry(row, width=12)
    key_entry.pack(side="left", padx=2)

    value_entry = tk.Entry(row, width=12)
    value_entry.pack(side="left", padx=2)

    type_var = tk.StringVar(value="string")
    type_menu = tk.OptionMenu(row, type_var, "string", "int", "bool")
    type_menu.pack(side="left", padx=2)

    def delete():
        setting_rows.remove((key_entry, value_entry, type_var))
        row.destroy()

    tk.Button(row, text="X", width=2, command=delete).pack(side="left", padx=2)

    setting_rows.append((key_entry, value_entry, type_var))

def add_setting_row(key="", value="", type_="string"):
    row = tk.Frame(scrollable_frame)
    row.pack(fill="x", pady=2)

    key_entry = tk.Entry(row, width=12)
    key_entry.insert(0, key)
    key_entry.pack(side="left", padx=2)

    value_entry = tk.Entry(row, width=12)
    value_entry.insert(0, value)
    value_entry.pack(side="left", padx=2)

    type_var = tk.StringVar(value=type_)
    tk.OptionMenu(row, type_var, "string", "int", "bool").pack(side="left", padx=2)

    def delete():
        setting_rows.remove((key_entry, value_entry, type_var))
        row.destroy()

    tk.Button(row, text="X", width=2, command=delete).pack(side="left", padx=2)

    setting_rows.append((key_entry, value_entry, type_var))

def add_preset():
    win = tk.Toplevel(root)
    win.title("Add Preset")
    win.geometry("220x120")

    tk.Label(win, text="Select Preset:").pack(pady=5)

    preset_var = tk.StringVar(value="App / Server")
    tk.OptionMenu(win, preset_var, *PRESETS.keys()).pack()

    def confirm():
        preset = PRESETS[preset_var.get()]
        for key, (value, type_) in preset.items():
            add_setting_row(key, value, type_)
        win.destroy()

    tk.Button(win, text="Add", command=confirm).pack(pady=10)

root = tk.Tk()
root.title("Config Generator")
root.geometry("300x350")

tk.Label(root, text="Extra Settings:").pack(pady=5)

settings_frame = tk.Frame(root)
settings_frame.pack(pady=5)

canvas = tk.Canvas(settings_frame, height=120, width=280)
def _on_mousewheel(event):
    canvas.yview_scroll(-1 * (event.delta // 120), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)
scrollbar = tk.Scrollbar(settings_frame, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

tk.Button(root, text="Save Configuration", command=save_config).pack(pady=20)

tk.Button(root, text="Add Setting", command=add_setting).pack(pady=5)

tk.Button(root, text="Add Preset", command=add_preset).pack(pady=5)

tk.Label(root, text="*Config Gen created by CrispySoda404").pack(side="bottom", pady=5)
root.mainloop()