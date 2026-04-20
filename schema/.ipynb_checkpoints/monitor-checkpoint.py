EXPECTED_KEYS = {"title" , "price"}
def check_schema(data):
    for item in data:
        if set(item.keys()) != EXPECTED_KEYS:
            raise Exception("keys not matching")
        