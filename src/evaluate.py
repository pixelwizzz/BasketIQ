import pandas as pd


def split_data(transactions, train_ratio=0.8):
    """Splits the transaction list into training and testing sets."""
    split_idx = int(len(transactions) * train_ratio)
    train_data = transactions[:split_idx]
    test_data = transactions[split_idx:]
    print(f"Data split: {len(train_data)} train baskets, {len(test_data)} test baskets.")
    return train_data, test_data


def evaluate_rules_on_test_set(rules_df, test_transactions):
    """
    Checks how the rules generated from the training set perform on unseen test data.
    """
    print("\nEvaluating rules on test data...")
    test_results = []

    # Convert test transactions to sets for faster subset checking
    test_sets = [set(t) for t in test_transactions]

    for _, row in rules_df.iterrows():
        antecedents = row['antecedents']
        consequents = row['consequents']
        train_confidence = row['confidence']

        antecedent_count = 0
        rule_hit_count = 0

        for basket in test_sets:
            # If the "If" part is in the basket
            if antecedents.issubset(basket):
                antecedent_count += 1
                # If the "Then" part is also in the basket
                if consequents.issubset(basket):
                    rule_hit_count += 1

        # Calculate how confident the rule was on the NEW data
        if antecedent_count > 0:
            test_confidence = rule_hit_count / antecedent_count
        else:
            test_confidence = 0

        test_results.append({
            'Rule': f"{set(antecedents)} -> {set(consequents)}",
            'Train Confidence': round(train_confidence, 2),
            'Test Confidence': round(test_confidence, 2),
            'Difference': round(train_confidence - test_confidence, 2),
            'Test Occurrences': rule_hit_count
        })

    evaluation_df = pd.DataFrame(test_results)
    # Sort by the smallest difference to see the most stable rules first
    evaluation_df = evaluation_df.sort_values(by='Difference', key=abs)

    return evaluation_df