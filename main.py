"""Scrape Amazon Prime Video titles, ratings, and synopses, then generate word clouds by rating tier."""

import matplotlib.pyplot as plt
import pandas as pd
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from wordcloud import WordCloud

STOREFRONT_URL = "https://www.amazon.com/gp/video/storefront/"
VIDEO_DETAIL_PATH = "/gp/video/detail/"

# Target HTML tags and CSS classes on Prime Video detail pages
TITLE_SELECTOR = ("h1", "_1GTSsh _2Q73m9")
RATING_SELECTOR = ("span", "XqYSS8 AtzNiv")
SYNOPSIS_SELECTOR = ("div", "_3qsVvm _1wxob_")


def extract_field(soup, tag, class_name, is_rating=False):
    """Extract text (or float rating) from the first matching HTML element."""
    element = soup.find(tag, class_=class_name)
    if element is None:
        return None

    text = element.get_text(strip=True)
    if not is_rating:
        return text or None

    try:
        return float(text[-3:])
    except ValueError:
        return None


def collect_video_links(driver):
    """Collect unique Prime Video detail page URLs from the storefront."""
    driver.get(STOREFRONT_URL)
    anchors = driver.find_elements(By.XPATH, "//a[@href]")

    links = []
    for anchor in anchors:
        href = anchor.get_attribute("href")
        if href and VIDEO_DETAIL_PATH in href:
            links.append(href)

    return list(dict.fromkeys(links))


def generate_wordcloud(df, filename):
    """Generate and save a word cloud PNG from non-empty synopses."""
    synopses = df["Synopsis"].dropna().astype(str).tolist()
    if len(synopses) <= 1:
        return

    text = " ".join(synopses)
    cloud = WordCloud(width=800, height=400, background_color="black").generate(text)

    plt.figure(figsize=(8, 4))
    plt.imshow(cloud, interpolation="bilinear")
    plt.axis("off")
    plt.tight_layout(pad=0)
    plt.savefig(f"{filename}.png", bbox_inches="tight")
    plt.close()


def main():
    """Scrape Prime Video pages, save PrimeVid.csv, and build rating-tier word clouds."""
    # Selenium 4+ automatically resolves ChromeDriver via Selenium Manager
    driver = webdriver.Chrome()
    try:
        video_links = collect_video_links(driver)
        records = []
        for url in video_links:
            driver.get(url)
            soup = BeautifulSoup(driver.page_source, "html.parser")
            records.append(
                {
                    "Title": extract_field(soup, *TITLE_SELECTOR),
                    "Rating": extract_field(soup, *RATING_SELECTOR, is_rating=True),
                    "Synopsis": extract_field(soup, *SYNOPSIS_SELECTOR),
                }
            )
    finally:
        driver.quit()

    df = pd.DataFrame(records, columns=["Title", "Rating", "Synopsis"])
    df.to_csv("PrimeVid.csv", index=False, encoding="utf-8")

    generate_wordcloud(df[df["Rating"] < 6], "below6")
    generate_wordcloud(df[(df["Rating"] >= 6) & (df["Rating"] < 8)], "6to7")
    generate_wordcloud(df[df["Rating"] >= 8], "above8")


if __name__ == "__main__":
    main()
