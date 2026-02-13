import requests
import os
import time

# Create output folder
output_folder = "crawl_output"
os.makedirs(output_folder, exist_ok=True)

# Open index file
index_file = open("index.txt", "w", encoding="utf-8")

# Read URLs
with open("urls.txt", "r", encoding="utf-8") as f:
    urls = [line.strip().split(" ", 1)[1] for line in f if line.strip()]

file_number = 1

for url in urls:
    try:
        print(f"Downloading: {url}")

        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            # Save full HTML (with markup)
            file_path = os.path.join(output_folder, f"{file_number}.txt")
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(response.text)

            # Write to index.txt
            index_file.write(f"{file_number} {url}\n")

            file_number += 1
            time.sleep(1)  # polite delay

        else:
            print(f"Failed: {url} (Status: {response.status_code})")

    except Exception as e:
        print(f"Error with {url}: {e}")

index_file.close()
print("Download finished.")
