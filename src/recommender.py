def recommend_items(current_basket, rules_df, top_n=3):
    """
    Takes a user's current basket and returns a list of recommended items.
    """
    recommendations = set()
    current_basket_set = set([item.strip().lower() for item in current_basket])

    # Iterate through the rules
    for _, row in rules_df.iterrows():
        antecedents = row['antecedents']
        consequents = row['consequents']

        # If the user has ALL the items required to trigger the rule
        if antecedents.issubset(current_basket_set):
            # Add the consequents to our recommendations
            for item in consequents:
                if item not in current_basket_set:
                    recommendations.add(item)

        # Stop once we hit our target number of recommendations
        if len(recommendations) >= top_n:
            break

    return list(recommendations)[:top_n]