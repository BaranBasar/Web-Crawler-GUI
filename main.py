import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import messagebox
import threading
import random
from PIL import Image, ImageTk

target_url = ""
foundLinks = []

BG_COLOR = "#050805"
WIDGET_BG = "#0D150D"
TEXT_COLOR = "#E0FFE0"
ACCENT_COLOR = "#00FF41"

window = tk.Tk()
window.title("Web Crawler GUI - Matrix Edition")
window.geometry("600x700")
window.resizable(False, False)

bg_canvas = tk.Canvas(window, width=600, height=700, bg=BG_COLOR, highlightthickness=0)
bg_canvas.place(x=0, y=0)

MATRIX_CHARS = "01アイウエオカキクケコサシスセソタチツテトナニヌネノ$#@%&*"
FONT_SIZE = 14
COLUMNS = 600 // FONT_SIZE
drops = [random.randint(-30, 0) for _ in range(COLUMNS)]

def animate_matrix():
    bg_canvas.delete("rain")
    for i in range(COLUMNS):
        y_pos = drops[i] * FONT_SIZE
        x_pos = i * FONT_SIZE

        trail_colors = ["#00FF41", "#00CC33", "#009926", "#00661A", "#00330D", "#001A06"]
        for step, color in enumerate(trail_colors):
            char_y = y_pos - (step * FONT_SIZE)
            if 0 <= char_y <= 700:
                char = random.choice(MATRIX_CHARS)
                draw_color = "#CCFFCC" if step == 0 else color
                bg_canvas.create_text(
                    x_pos + 7, char_y,
                    text=char,
                    fill=draw_color,
                    font=("Consolas", 11, "bold" if step == 0 else "normal"),
                    tags="rain"
                )

        drops[i] += 1
        if y_pos - (len(trail_colors) * FONT_SIZE) > 700 and random.random() > 0.95:
            drops[i] = random.randint(-15, 0)

    window.after(65, animate_matrix)

logo_img = Image.open("cyber-crime.png")
resized_image = logo_img.resize((100, 100))
logo_img = ImageTk.PhotoImage(resized_image)
logo_label = tk.Label(window, image=logo_img, bg=BG_COLOR)
logo_label.pack(pady=(20, 10))

url_label = tk.Label(window, text="[ ENTER TARGET URL ]", bg=BG_COLOR, fg=ACCENT_COLOR, font=("Consolas", 11, "bold"))
url_label.pack(pady=(5, 5))

url_entry = tk.Entry(
    window, width=48, bg=WIDGET_BG, fg=ACCENT_COLOR,
    insertbackground=ACCENT_COLOR, font=("Consolas", 11),
    relief="solid", bd=1, highlightthickness=1, highlightbackground="#00661A", highlightcolor=ACCENT_COLOR
)
url_entry.pack(pady=(0, 15), ipady=6)

scan_button = tk.Button(
    window, text="START CRAWLING", bg=ACCENT_COLOR, fg="#050805",
    activebackground="#00CC33", font=("Consolas", 11, "bold"), relief="flat", cursor="hand2"
)
scan_button.pack(pady=(0, 15), ipadx=18, ipady=6)

count_label = tk.Label(window, text="LINKS FOUND: 0", bg=BG_COLOR, fg=ACCENT_COLOR, font=("Consolas", 10, "bold"))
count_label.pack(pady=(0, 5))

result_text = tk.Text(
    window, width=64, height=18, bg=WIDGET_BG, fg=ACCENT_COLOR,
    font=("Consolas", 10), relief="solid", bd=1,
    highlightthickness=1, highlightbackground="#00661A", highlightcolor=ACCENT_COLOR
)
result_text.pack(pady=(5, 0))

def make_request(url):
    try:
        response = requests.get(url, timeout=5)
        content_type = response.headers.get("content-type", "")
        if "text/html" not in content_type:
            return None
        return BeautifulSoup(response.content, "html.parser")
    except requests.RequestException:
        return None

def update_ui(found_link, count):
    result_text.insert(tk.END, f"> {found_link}\n")
    result_text.see(tk.END)
    count_label.config(text=f"LINKS FOUND: {count}")

def crawl(url):
    links = make_request(url)
    if not links:
        return

    for link in links.find_all('a'):
        found_link = link.get('href')
        if found_link:
            if "#" in found_link:
                found_link = found_link.split("#")[0]
            if found_link.startswith("/"):
                found_link = target_url + found_link
            if target_url in found_link and found_link not in foundLinks:
                foundLinks.append(found_link)
                window.after(0, update_ui, found_link, len(foundLinks))
                crawl(found_link)

def run_crawler(url):
    crawl(url)
    window.after(0, lambda: scan_button.config(state="normal", text="START CRAWLING"))

def start_crawling():
    global target_url
    url = url_entry.get().strip().rstrip("/")
    if not url:
        messagebox.showerror("Error", "Please enter a full link")
        return
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    target_url = url
    foundLinks.clear()
    count_label.config(text="LINKS FOUND: 0")
    result_text.delete("1.0", tk.END)
    scan_button.config(state="disabled", text="CRAWLING...")

    threading.Thread(target=run_crawler, args=(url,), daemon=True).start()

scan_button.config(command=start_crawling)
animate_matrix()
window.mainloop()
