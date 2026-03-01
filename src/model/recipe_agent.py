class RecipeAgent:

    def summarize(self, recipes, ingredients):
        if not recipes:
            return None

        summary = f"I found {len(recipes)} recipes based on your ingredients : {ingredients}.\n"
        summary += "Here are some quick insights: \n\n"

        cuisines = {}

        for hit in recipes:
            cuisine = hit["recipe"]["cuisineType"][0] if hit["recipe"]["cuisineType"] else "Unknown"
            cuisines[cuisine] = cuisines.get(cuisine, 0) + 1

        for c, count in cuisines.items():
            summary += f"- {count} {c.capitalize()} recipes\n"

        return summary

    def extra_suggestions(self, ingredients):
        suggestions = {
            "tomato": "Try adding basil or cheese for Italian-style dishes.",
            "onion": "Onion pairs well with garlic, ginger, and butter.",
            "paneer": "Paneer goes great with spinach, peas, or masala base.",
            "potato": "Potatoes work with cumin, turmeric, and chili flakes."
        }

        result = []
        for ing in ingredients.split(','):
            ing = ing.strip().lower()
            if ing in suggestions:
                result.append(f"- {suggestions[ing]}")

        if not result:
            return "No extra suggestion available."

        return "\n".join(result)