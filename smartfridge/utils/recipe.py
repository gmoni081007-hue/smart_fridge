def recommend_recipes(ingredient_names):
    """Return recipe suggestions based on the inventory contents."""
    available = {name.lower() for name in ingredient_names}
    recipes = []

    if available.intersection({"banana", "apple"}):
        recipes.append(
            {
                "name": "Fruit Smoothie",
                "ingredients": ["banana", "apple", "milk"],
                "steps": ["Blend the fruit with milk until smooth.", "Serve chilled."],
            }
        )

    if available.intersection({"broccoli", "carrot", "banana"}):
        recipes.append(
            {
                "name": "Veggie Stir Fry",
                "ingredients": ["broccoli", "carrot", "soy sauce", "garlic"],
                "steps": ["Saute the vegetables in a hot pan.", "Add soy sauce and serve."],
            }
        )

    if available.intersection({"sandwich", "broccoli"}):
        recipes.append(
            {
                "name": "Quick Sandwich Plate",
                "ingredients": ["sandwich", "broccoli"],
                "steps": ["Toast the sandwich if desired.", "Serve with fresh broccoli on the side."],
            }
        )

    if available.intersection({"pizza", "orange"}):
        recipes.append(
            {
                "name": "Pizza Picnic",
                "ingredients": ["pizza", "orange"],
                "steps": ["Warm the pizza.", "Serve with orange slices."],
            }
        )

    if not recipes:
        recipes.append(
            {
                "name": "Mixed Snack Bowl",
                "ingredients": ["any detected food item"],
                "steps": ["Use the available items as a simple snack platter."],
            }
        )

    return recipes
