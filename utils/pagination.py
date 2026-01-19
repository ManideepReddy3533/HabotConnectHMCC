def paginate(items, page=1, per_page=10):
    start = (page - 1) * per_page
    end = start + per_page
    return items[start:end]
