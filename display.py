def display_knowledge_base(kb):
    """Prints the knowledge base in a clear,hierachical format"""
    for category_name,category_data in kb.items():
        print(f"{category_name.upper()}")
        for subcategory in category_data["sub_categories"]:
            print(f" {subcategory['name']}")
            for item in subcategory["items"]:
                print(f"-{item['name']}")
                print(f"{item['description']}")
                print() #insert blank line for readability
                print("\n") #add separation between categories
        