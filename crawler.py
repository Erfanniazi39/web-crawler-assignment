import requests
from bs4 import BeautifulSoup
import os
from urllib.parse import urljoin, urlparse

START_URL = "https://www.hivemq.com/blog/mqtt-essentials-part-1-introducing-mqtt/"
BASE_DOMAIN = "www.hivemq.com"
MAX_PAGES = 100

visited = set()
to_visit = [START_URL]

output_folder = "crawl_output"
os.makedirs(output_folder, exist_ok=True)

index_file = open("urls.txt", "w", encoding="utf-8")

file_count = 1


def is_valid_blog_url(url):
    parsed = urlparse(url)
    return (
        parsed.netloc == BASE_DOMAIN
        and "/blog/" in parsed.path
        and not parsed.path.endswith((".jpg", ".png", ".css", ".js", ".pdf"))
    )


while to_visit and file_count <= MAX_PAGES:
    url = to_visit.pop(0)

    if url in visited:
        continue

    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            continue

        print(f"Downloading: {url}")

        # Save full HTML (with markup)
        file_path = os.path.join(output_folder, f"{file_count}.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(response.text)

        # Write to index.txt
        index_file.write(f"{file_count} {url}\n")

        visited.add(url)
        file_count += 1

        # Parse links
        soup = BeautifulSoup(response.text, "html.parser")
        for link in soup.find_all("a", href=True):
            full_url = urljoin(url, link["href"])

            if is_valid_blog_url(full_url) and full_url not in visited:
                to_visit.append(full_url)

    except Exception as e:
        print(f"Error with {url}: {e}")

index_file.close()

print("Crawling finished.")
