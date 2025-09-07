import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image():
    
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Prompt user for image URL
    url = input("Enter the image URL: ").strip()

    # Create directory if it doesn't exist
    save_dir = Path("Fetched_Images")
    save_dir.mkdir(exist_ok=True)

    try:
        # Try to get the image from the URL
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError if status != 200

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:  # fallback if URL ends with /
            filename = "downloaded_image.jpg"

        # Ensure filename is safe
        filepath = save_dir / filename

        # Write image to file
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully saved as: {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL format. Please include http:// or https://")
    except requests.exceptions.ConnectionError:
        print("❌ Failed to connect to the server. Check your internet connection.")
    except requests.exceptions.Timeout:
        print("❌ The request timed out. Try again later.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP error occurred: {e}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
