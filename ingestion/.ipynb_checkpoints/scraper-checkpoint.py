# ingestion/scraper.py

from playwright.sync_api import sync_playwright

def books_data():
    data = []

    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        page = browser.new_page()

        page.goto("https://books.toscrape.com/")

        items = page.locator(".product_pod").all()

        for item in items:
            title = item.locator("h3 a").get_attribute("title")
            price_text = item.locator(".price_color").inner_text()
            price = float(price_text.replace("£", ""))

            data.append({"title": title, "price": price})

        browser.close()

    return data
