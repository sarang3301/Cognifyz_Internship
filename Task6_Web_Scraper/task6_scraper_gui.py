import tkinter as tk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText

import requests
from bs4 import BeautifulSoup

BG, CARD, FIELD = "#0f172a", "#1e293b", "#334155"
TEXT, MUTED, ACCENT = "#f8fafc", "#94a3b8", "#6366f1"
FONT = "Segoe UI"


def fetch_page(url):
    status.config(text="Loading...")
    window.update_idletasks()
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as error:
        status.config(text="Could not load the page")
        messagebox.showerror("Error", str(error))
        return None
    return BeautifulSoup(response.content, "html.parser")


def show_results(heading, items):
    output.config(state="normal")
    output.delete("1.0", tk.END)
    output.insert(tk.END, heading + "\n\n", "heading")
    for number, (main, detail) in enumerate(items, start=1):
        output.insert(tk.END, f"{number}. {main}\n")
        if detail:
            output.insert(tk.END, f"     {detail}\n", "detail")
        output.insert(tk.END, "\n")
    output.config(state="disabled")
    status.config(text=f"{len(items)} results found")


def scrape_quotes():
    soup = fetch_page("https://quotes.toscrape.com")
    if soup is None:
        return
    items = []
    for box in soup.select("div.quote"):
        quote = box.select_one("span.text").get_text(strip=True)
        author = box.select_one("small.author").get_text(strip=True)
        items.append((quote, "Author: " + author))
    show_results("Quotes", items)


def scrape_books():
    soup = fetch_page("https://books.toscrape.com")
    if soup is None:
        return
    items = []
    for book in soup.select("article.product_pod"):
        title = book.select_one("h3 a")["title"]
        price = book.select_one("p.price_color").get_text(strip=True)
        items.append((title, "Price: " + price))
    show_results("Books and Prices", items)


def scrape_headings():
    url = url_entry.get().strip()
    if not url:
        messagebox.showwarning("Missing address", "Enter a website address.")
        return
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    soup = fetch_page(url)
    if soup is None:
        return
    title = soup.title.get_text(strip=True) if soup.title else "No title"
    items = [(h.get_text(" ", strip=True), "")
             for h in soup.select("h1, h2, h3")[:20]]
    show_results(title, items)


window = tk.Tk()
window.title("Web Scraper")
window.geometry("780x600")
window.configure(bg=BG)

tk.Label(window, text="🌐 Web Scraper", bg=BG, fg=TEXT,
         font=(FONT, 22, "bold")).pack(anchor="w", padx=25, pady=(20, 10))

card = tk.Frame(window, bg=CARD, padx=18, pady=14)
card.pack(fill="x", padx=25)

tk.Label(card, text="Website address (for headings)", bg=CARD, fg=MUTED,
         font=(FONT, 10)).pack(anchor="w")
url_entry = tk.Entry(card, bg=FIELD, fg=TEXT, insertbackground=TEXT,
                     relief="flat", font=(FONT, 12))
url_entry.pack(fill="x", ipady=7, pady=(3, 12))
url_entry.insert(0, "example.com")

buttons = tk.Frame(card, bg=CARD)
buttons.pack(anchor="w")
for label, color, action in [
    ("Quotes", ACCENT, scrape_quotes),
    ("Books", "#16a34a", scrape_books),
    ("Get Headings", "#0284c7", scrape_headings),
]:
    tk.Button(buttons, text=label, command=action, bg=color, fg="white",
              relief="flat", cursor="hand2", font=(FONT, 10, "bold"),
              padx=18, pady=5).pack(side="left", padx=(0, 10))

status = tk.Label(window, text="Choose an option", bg=BG, fg=MUTED,
                  font=(FONT, 10))
status.pack(anchor="w", padx=25, pady=8)

output = ScrolledText(window, bg=CARD, fg=TEXT, relief="flat", wrap="word",
                      font=(FONT, 11), padx=15, pady=12, state="disabled")
output.pack(fill="both", expand=True, padx=25, pady=(0, 20))
output.tag_configure("heading", foreground="#a5b4fc", font=(FONT, 15, "bold"))
output.tag_configure("detail", foreground="#4ade80")

window.mainloop()