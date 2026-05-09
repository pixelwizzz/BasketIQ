import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules


def train_apriori_model(df_encoded, min_support=0.01, min_lift=1.2):
    """Runs the Apriori algorithm and generates association rules."""
    print(f"Running Apriori with min_support={min_support}...")
    frequent_itemsets = apriori(df_encoded, min_support=min_support, use_colnames=True)

    print(f"Generating rules with min_lift={min_lift}...")
    rules = association_rules(frequent_itemsets, metric="lift", min_threshold=min_lift)

    rules = rules.sort_values(by=["lift", "confidence"], ascending=[False, False])
    print(f"Model training complete. Found {len(rules)} rules.")

    return rules


def save_rules(rules_df, output_path):
    """Saves the generated rules to a CSV file without modifying the original memory."""
    df_to_save = rules_df.copy()
    df_to_save["antecedents"] = df_to_save["antecedents"].apply(lambda x: ", ".join(sorted(x)))
    df_to_save["consequents"] = df_to_save["consequents"].apply(lambda x: ", ".join(sorted(x)))
    df_to_save.to_csv(output_path, index=False)
    print(f"Rules saved to {output_path}")


def load_rules(file_path):
    """Loads rules from a CSV and converts strings back to sets."""
    rules_df = pd.read_csv(file_path)
    rules_df["antecedents"] = rules_df["antecedents"].apply(lambda x: set(i.strip() for i in x.split(",")))
    rules_df["consequents"] = rules_df["consequents"].apply(lambda x: set(i.strip() for i in x.split(",")))
    return rules_df