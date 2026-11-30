import textwrap

import requests
from bs4 import BeautifulSoup


def fetch_page(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"Could not fetch the page: {error}")
        return None
    return BeautifulSoup(response.content, "html.parser")


def scrape_quotes():
    soup = fetch_page("https://quotes.toscrape.com")
    if soup is None:
        return

    print("\n--- QUOTES ---")
    for number, box in enumerate(soup.select("div.quote"), start=1):
        text = box.select_one("span.text").get_text(strip=True)
        author = box.select_one("small.author").get_text(strip=True)
        print(f"\n{number}. {textwrap.fill(text, 70)}")
        print(f"   - {author}")


def scrape_books():
    soup = fetch_page("https://books.toscrape.com")
    if soup is None:
        return

    print(f"\n{'No.':<5}{'Title':<45}Price")
    print("-" * 60)
    for number, book in enumerate(soup.select("article.product_pod"), start=1):
        title = book.select_one("h3 a")["title"]
        price = book.select_one("p.price_color").get_text(strip=True)
        short_title = textwrap.shorten(title, width=42, placeholder="...")
        print(f"{number:<5}{short_title:<45}{price}")


def scrape_headings():
    url = input("Enter website address: ").strip()
    if not url:
        print("Address cannot be empty.")
        return
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    soup = fetch_page(url)
    if soup is None:
        return

    title = soup.title.get_text(strip=True) if soup.title else "No title"
    print(f"\nPage title: {title}")

    headings = soup.select("h1, h2, h3")
    if not headings:
        print("No headings found.")
    for heading in headings[:20]:
        print(f"- {heading.get_text(' ', strip=True)}")


while True:
    print("\n=== WEB SCRAPER ===")
    print("1. Quotes")
    print("2. Books and prices")
    print("3. Headings from any website")
    print("4. Exit")
    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        scrape_quotes()
    elif choice == "2":
        scrape_books()
    elif choice == "3":
        scrape_headings()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")