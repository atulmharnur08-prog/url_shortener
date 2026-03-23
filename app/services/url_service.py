from app.utils.generator import generate_short_code

url_store = {}

def create_short_url(long_url):
    short_code = generate_short_code()

    while short_code in url_store:
        short_code = generate_short_code()

    url_store[short_code] = {
        "long_url": long_url,
        "clicks": 0
    }

    return short_code

def get_long_url(short_code):
    if short_code in url_store:
        url_store[short_code]["clicks"] += 1
        return url_store[short_code]["long_url"]

    return None

def get_click_count(short_code):
    if short_code in url_store:
        return url_store[short_code]["clicks"]

    return None