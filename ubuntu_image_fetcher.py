import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def fetch_image():
    url = input("Enter the image URL: ").strip()
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        filename = os.path.basename(urlparse(url).path)
        if not filename:
            filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        file_path = os.path.join(folder, filename)
        with open(file_path, "wb") as f:
            f.write(response.content)
        print(f"✅ Saved as {file_path}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    fetch_image()
