import streamlit as st
from api.edamam_client import get_recipes
from model.recipe_agent import RecipeAgent

st.set_page_config(page_title="AI Recipe Generator", layout="wide")
st.markdown("""
<style>
.recipe card {
    background-color : #0f172a;
    padding : 14px;
    border-radius ; 16px;
    box-shadow : 0 8px 20px rgba(0, 0, 0, 0.35);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.recipe-image-container {
    height: 200px;
    width: 100%;
    overflow: hidden;
    border-radius: 12px;
}

.recipe-image-container img {
    height: 100%;
    width: 100%;
    object-fit: cover;
}

.recipe-title {
    font-size: 16px;
    font-weight: 600;
    line-height: 1.3;
    height: 2.6em;
    overflow: hidden;
    
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    
    margin: 10px 0;
}

.recipe-link {
    display : inline;
    margin-top: 8px;
    color : #38bdf8;
    font-weight : 600;
    text-decoration : none;
}

.recipe-link:hover {
    text-decoration : underline;
}
</style>
""", unsafe_allow_html= True)

left_col, middle_col, right_col = st.columns(spec=[1, 4, 1])

with middle_col:
    st.title("AI Recipe Generator")
    st.write("Enter the ingredients and get smart recipe ideas!")
    ingredients = st.text_input("Ingredients (comma separated)", "")

    diet = st.selectbox(
        "Select Diet(optional):",
        ["None", "Balanced", "High-Fiber", "High-Protein", "Low-Carb", "Low-Fat"]
    )

    if st.button("Generate Recipes"):
        if not ingredients.strip():
            st.warning("Please enter some ingredients!")
        else:

            with st.spinner("Searching tasty recipes for you..."):
                diet_param = None if diet == "None" else diet.lower()
                recipes = get_recipes(ingredients, diet=diet_param)

            if not recipes:
                st.error("No recipes found. Try different ingredients!")
            else:
                agent = RecipeAgent()

                st.write("Summary")
                st.write(agent.summarize(recipes, ingredients))

                st.write("Extra Suggestion: ")
                st.write(agent.extra_suggestions(ingredients))

                st.write("All Recipes")
                cards_per_row = 3
                for i in range(0, len(recipes), cards_per_row):
                    row = st.columns(cards_per_row)

                    for col, hit in zip(row, recipes[i:i+cards_per_row]):
                        recipe = hit["recipe"]
                        with col:
                            st.markdown(f"""
                            <div class = "recipe card">
                                <div class = "recipe-image-container"><img src = "{recipe['image']}"/></div>
                                <div class = "recipe-title">{recipe['label']}</div>
                                <a class = "recipe-link" href = {recipe['url']})> View Link </a>
                            </div>
                            """, unsafe_allow_html= True)
