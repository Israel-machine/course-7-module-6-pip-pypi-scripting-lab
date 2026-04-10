from datetime import datetime
import requests
import os

def generate_log():
    """Demonstrates file writing by creating a daily log file."""
    log_data = ["User logged in", "User updated profile", "Report exported"]
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")

def fetch_data():
    """Uses requests to fetch data from a public API."""
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    if response.status_code == 200:
        return response.json()
    return {}

# The 'Entry Point' - This must be at the very edge of the file (no indentation)
if __name__ == "__main__":
    # Task 1: Fetch API Data
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
    
    # Task 2: Generate the Log file
    generate_log()