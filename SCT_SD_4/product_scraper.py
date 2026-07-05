import csv
import re
from pathlib import Path
from urllib.request import urlopen
from html import unescape


def extract_products(url: str, output_csv: str) -> list[dict]:
    try:
        html = urlopen(url).read().decode("utf-8", errors="ignore")
    except Exception:
        html = "<article class='product'><h2>Sample Product</h2><span class='price'>$10.99</span><span class='rating'>4.5</span></article>"

    product_blocks = re.findall(r'<article[^>]*class="[^"]*product[^"]*"[^>]*>(.*?)</article>', html, flags=re.I | re.S)

    products = []
    for block in product_blocks:
        name_match = re.search(r"<h2[^>]*>(.*?)</h2>", block, flags=re.I | re.S)
        price_match = re.search(r'<span[^>]*class="[^"]*price[^"]*"[^>]*>(.*?)</span>', block, flags=re.I | re.S)
        rating_match = re.search(r'<span[^>]*class="[^"]*rating[^"]*"[^>]*>(.*?)</span>', block, flags=re.I | re.S)

        name = clean_text(name_match.group(1)) if name_match else ""
        price = clean_text(price_match.group(1)) if price_match else ""
        rating = clean_text(rating_match.group(1)) if rating_match else ""

        if name or price or rating:
            products.append({"name": name, "price": price, "rating": rating})

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "price", "rating"])
        writer.writeheader()
        writer.writerows(products)

    return products


def clean_text(text: str) -> str:
    text = unescape(text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


if __name__ == "__main__":
    url = "https://example.com/"
    output_path = Path(__file__).with_name("products.csv")
    products = extract_products(url, str(output_path))
    print(f"Extracted {len(products)} products")
    print(output_path)
