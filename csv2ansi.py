import tkinter as tk
from tkinter import filedialog, messagebox
import csv
import html
import os
import re

def clean_text(text):
    # Remove invisible Unicode marks like LRM (\u200e) and RLM (\u200f)
    return re.sub(r'[\u200e\u200f]', '', text)

def convert_file():
    # Ask user to pick input CSV
    input_path = filedialog.askopenfilename(
        title="Select CSV file",
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
    )
    if not input_path:
        return

    # Ask user where to save output
    output_path = filedialog.asksaveasfilename(
        title="Save converted CSV",
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")]
    )
    if not output_path:
        return

    try:
        # Read as UTF-8 (original encoding)
        with open(input_path, "r", encoding="utf-8", newline="") as infile:
            reader = csv.reader(infile)
            rows = []
            for row in reader:
                # Decode HTML entities
                #new_row = [html.unescape(cell) for cell in row]
                new_row = [clean_text(html.unescape(cell)) for cell in row]
                rows.append(new_row)

        # Write out as ANSI (Windows-1252)
        with open(output_path, "w", encoding="cp1252", newline="") as outfile:
            writer = csv.writer(outfile)
            writer.writerows(rows)

        messagebox.showinfo("Success", f"File converted!\nSaved to:\n{os.path.basename(output_path)}")

    except Exception as e:
        print(e)
        messagebox.showerror("Error", f"Conversion failed:\n{e}")

# --- GUI Setup ---
root = tk.Tk()
root.title("CSV French Accent Converter")

label = tk.Label(root, text="Convert UTF-8/HTML entities to ANSI French accents in CSV", padx=20, pady=10)
label.pack()

convert_btn = tk.Button(root, text="Select and Convert CSV", command=convert_file, width=30, height=2)
convert_btn.pack(pady=20)

root.mainloop()