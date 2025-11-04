def categorize_transaction(transactions):
    categories = {"Food": [], "Travel": [], "Shopping": [], "Bills": [], "Other": []}

    for txn in transactions:
        name = txn.lower()
        if any(k in name for k in ["swiggy", "zomato", "restaurant"]):
            categories["Food"].append(txn)
        elif any(k in name for k in ["uber", "rapido", "makemytrip", "irctc"]):
            categories["Travel"].append(txn)
        elif any(k in name for k in ["amazon", "flipkart", "myntra"]):
            categories["Shopping"].append(txn)
        elif any(k in name for k in ["electricity", "water", "bill"]):
            categories["Bills"].append(txn)
        else:
            categories["Other"].append(txn)

    return categories
