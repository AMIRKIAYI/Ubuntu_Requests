# """
# Ubuntu-Inspired Image Fetcher
# -----------------------------
# This program downloads one or more images from the web and saves them to a
# folder called 'Fetched_Images'. It embodies Ubuntu principles:
# - Community (fetching from the web),
# - Respect (graceful error handling),
# - Sharing (organizing images for later appreciation).
# """

import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    # """
    # Extract a filename from the URL.
    # If the URL does not include a file name, generate one from a hash of the URL.
    # """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    # If no filename or no extension is present, generate one
    if not filename or "." not in filename:
        # MD5 hash ensures uniqueness and avoids weird characters
        filename = f"image_{hashlib.md5(url.encode()).hexdigest()}.jpg"

    return filename

def fetch_image(url):
    # """
    # Download an image from a URL and save it to the Fetched_Images folder.
    # Includes:
    # - HTTP error handling
    # - Content-Type verification
    # - Duplicate prevention
    # """
    try:
        # 1. Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # 2. Fetch the image with respectful headers and timeout
        headers = {"User-Agent": "UbuntuImageFetcher/1.0"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()  # Raises for 4xx/5xx errors

        # 3. Check Content-Type header to ensure it’s an image
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image'):
            print(f"✗ URL does not appear to be an image: {url}")
            return

        # 4. Extract filename and check for duplicates
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        if os.path.exists(filepath):
            print(f"⚠ Image already exists, skipping: {filename}")
            return

        # 5. Save the image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        # Handles network errors, timeouts, DNS issues, etc.
        print(f"✗ Connection error while fetching {url}: {e}")
    except Exception as e:
        # Catches all other exceptions (e.g., permission errors)
        print(f"✗ An error occurred while processing {url}: {e}")

def main():
    # """
    # Main entry point. Prompts the user for one or more URLs.
    # """
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask for multiple URLs separated by commas
    urls_input = input("Please enter one or more image URLs (separated by commas): ")
    urls = [u.strip() for u in urls_input.split(",") if u.strip()]

    # Loop through and fetch each image
    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
