import requests
import os
from urllib.parse import urlparse


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)
    # Get URLs from user
    prompt = "Please enter the image URLs separated by commas: "
    urls = input(prompt).split(',')
    urls = [url.strip() for url in urls]  # Clean up whitespace
    urls = [url.strip() for url in urls]  # Clean up whitespace

    for url in urls:
        try:
            # Fetch the image
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raise exception for bad status codes
            
            # Extract filename from URL or generate one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)

            # If filename is empty, generate a unique name
            if not filename:
                filename = "downloaded_image.jpg"

            # Prevent downloading duplicate images
            filepath = os.path.join("Fetched_Images", filename)
            if os.path.exists(filepath):
                print(f"✗ Duplicate image: {filename} already exists.")
                continue
    
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(response.content)
                
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
        
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url}: {e}")
            print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
