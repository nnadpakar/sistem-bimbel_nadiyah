PAKET = {
    "silver": 8000000,
    "premium": 40000000
}

def generate_id(data):
    if not data:
        return 1
    return int(data[-1]["id"]) + 1