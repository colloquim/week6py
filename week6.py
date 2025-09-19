import requests
import os
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    urls = input("Please enter image URL(s), separated by spaces: ").split()
    
    os.makedirs("Fetched_Images", exist_ok=True)
    downloaded = set()
    
    for url in urls:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                filename = "downloaded_image.jpg"
            
            filepath = os.path.join("Fetched_Images", filename)
            
            if filename in downloaded:
                print(f"Skipped duplicate: {filename}")
                continue
            
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"Skipped non-image content from {url}")
                continue
            
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            downloaded.add(filename)
            
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred with {url}: {e}")
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
