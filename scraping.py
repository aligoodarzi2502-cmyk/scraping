import requests
from bs4 import BeautifulSoup
import csv

BASE_URL = "https://www.digikala.com"
PHONES_LIST_URL = "https://www.digikala.com/search/category-mobile-phone/"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36"
}

def fetch(url):
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        response.encoding = response.apparent_encoding
        return response.text
    except requests.RequestException as e:
        print("Error fetching:", e)
        return None

def parse(html):
    soup = BeautifulSoup(html, "lxml")
    results = []

    products = soup.find_all("div", class_="c-product-box")
    for product in products:
        a_tag = product.find("a", class_="js-product-url")
        if a_tag:
            title = a_tag.get_text(strip=True)
            link = a_tag.get("href")
            if link and link.startswith("/"):
                link = BASE_URL + link
            # اینجا می‌خوای آدرس محصول هم بگیری؟ منظور دقیق‌تر چیست؟ چون لینک خودش آدرس صفحه محصول است.
            # اگر منظورت همون لینک صفحه محصول هست که در لینک ذخیره شده.
            results.append({
                "title": title,
                "link": link
            })
    return results

def save_csv(items, filename="digikala_phones.csv"):
    if not items:
        print("هیچ داده‌ای برای ذخیره نیست.")
        return

    keys = items[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(items)

    print(f"فایل '{filename}' با موفقیت ذخیره شد.")

def main():
    html = fetch(PHONES_LIST_URL)
    if not html:
        return
    phones = parse(html)
    print(f"تعداد گوشی‌های پیدا شده: {len(phones)}")
    for phone in phones:
        print(phone["title"], "-", phone["link"])
    save_csv(phones)

if __name__ == "__main__":
    main()
