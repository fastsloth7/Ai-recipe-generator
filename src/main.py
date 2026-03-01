from api.edamam_client import get_recipes

def main():
    ingredients = input("Enter the ingredients (comma separated): ")
    recipes = get_recipes(ingredients)

    print(f"\nFound {len(recipes)} recipes:\n")

    for i, hit in enumerate(recipes[:5], start= 1):
        recipe = hit["recipe"]
        print(f"{i}. {recipe['label']}")
        print(f"    URL: {recipe['url']}\n")

if __name__ == "__main__":
    main()
