def validate_books(data):
    clean=[]

    for item in data:
        title=item.get("title")
        price=item.get("price")

        if not title or not price:
            continue
        clean.append({"title":title.strip(), "price": price})
    return clean