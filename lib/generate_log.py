from datetime import datetime

def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("Log data must be a list.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w", encoding="utf-8") as log_file:
        for entry in data:
            log_file.write(f"{entry}\n")

    return filename
