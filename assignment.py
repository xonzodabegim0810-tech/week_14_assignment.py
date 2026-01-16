def create_book_catalog(borrowed_books):
    borrowed_num = {}
    for book in borrowed_books:
        borrowed_num[book[0]] = book[1]
    return borrowed_num
def audit_returns(catalog, returned_isbns):
    catalog_set = set(catalog)
    returned_isbns_set = set(returned_isbns)
    overdue_books = catalog_set - returned_isbns_set
    unknown_returns = returned_isbns_set - catalog_set
    return overdue_books, unknown_returns
def format_overdue_report(catalog, overdue_isbns):
    report = [
        f"MISSING: {catalog[isbn]} (ISBN: {isbn})"
        for isbn in overdue_isbns
        if isbn in catalog
    ]
    return sorted(report, key=lambda x: x.split(": ")[1])
borrowed = [
    (1001, "The Great Gatsby", "John"),
    (1002, "1984", "Sarah"),
    (1003, "Python 101", "Mike")
]

returned = [1003, 1001, 9999]

catalog = create_book_catalog(borrowed)
overdue_isbns, unknown_returns = audit_returns(catalog, returned)
report = format_overdue_report(catalog, overdue_isbns)
print(f"Overdue ISBNs: {overdue_isbns}")
print(f"Unknown Returns: {unknown_returns}")
print("Report:", report)



