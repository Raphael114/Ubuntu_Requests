# Create a Python script that:

# Prompts the user for a URL containing an image

# Creates a directory called "Fetched_Images" if it doesn't exist

# Downloads the image from the provided URL

#Saves it to the Fetched_Images directory with an appropriate filename

# Handles errors gracefully, respecting that not all connections succeed

import os
import requests
from urllib.parse import urlparse
import uuid

def get_filename_from_url(url):
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)
    if not filename or '.' not in filename:
        # Generate a unique filename if not present or no extension
        filename = f'image_{uuid.uuid4().hex}.jpg'
    return filename

def main():
    url = input("Enter the image URL: ").strip()
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        if 'image' not in response.headers.get('Content-Type', ''):
            print("The URL does not point to an image.")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)
        print(f"Image saved as {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching image: {e}")

if __name__ == "__main__":
    main()