def valid_listing():
    return {
        "title": "BMW 320i",
        "description": "Bakımlı, temiz araç.",
        "price": 850000,
        "city": "Istanbul"
    }


def invalid_price_listing():
    return {
        "title": "BMW 320i",
        "description": "Test ilanı",
        "price": -100,
        "city": "Istanbul"
    }


def empty_title_listing():
    return {
        "title": "",
        "description": "Test ilanı",
        "price": 850000,
        "city": "Istanbul"
    }


def missing_price_listing():
    return {
        "title": "BMW 320i",
        "description": "Test ilanı",
        "city": "Istanbul"
    }