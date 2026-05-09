import os
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from src.model import train_apriori_model, save_rules
from src.evaluate import split_data, evaluate_rules_on_test_set

DATA_PATH = 'data/indian_transactions_3000.csv'


def load_raw_transactions(file_path):
    df = pd.read_csv(file_path)
    return df['Items'].dropna().apply(lambda x: [item.strip() for item in str(x).split(',')]).tolist()


def main():
    os.makedirs('outputs', exist_ok=True)

    # 1. Load raw data as lists
    print("--- 1. Loading & Splitting Data ---")
    all_transactions = load_raw_transactions(DATA_PATH)

    # 2. Split into Train (80%) and Test (20%)
    train_trans, test_trans = split_data(all_transactions, train_ratio=0.8)

    # 3. Encode ONLY the training data
    print("\n--- 2. Training the Model ---")
    te = TransactionEncoder()
    te_ary = te.fit(train_trans).transform(train_trans)
    df_train_encoded = pd.DataFrame(te_ary, columns=te.columns_)

    # 4. Generate Rules from Training Data
    # Increased minimum support and lift slightly for higher quality rules
    rules = train_apriori_model(df_train_encoded, min_support=0.015, min_lift=1.2)
    save_rules(rules, 'outputs/train_rules.csv')

    # 5. Evaluate on Test Data
    print("\n--- 3. Validating the Model ---")
    eval_report = evaluate_rules_on_test_set(rules, test_trans)
    eval_report.to_csv('outputs/evaluation_report.csv', index=False)

    # 6. Print the top 5 most stable rules
    print("\nTop 5 Most Stable Rules (Train vs Test Confidence):")
    print(eval_report.head(5).to_string(index=False))

    print("\nCheck outputs/evaluation_report.csv for the full validation report.")


if __name__ == "__main__":
    main()