from datetime import datetime
import requests

API_URL = "https://jsonplaceholder.typicode.com/posts/1"

def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def main():
    post = fetch_data()
    log_data = [
        "Fetched post from JSONPlaceholder",
        f"Post ID: {post.get('id', 'unknown')}",
        f"Title: {post.get('title', 'No title found')}",
        f"Body: {post.get('body', '')}",
    ]
    return generate_log(log_data)


if __name__ == "__main__":
    main()
