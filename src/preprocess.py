import pandas as pd
from mlxtend.preprocessing import TransactionEncoder


def load_and_encode_data(file_path):
    """
    Loads raw transaction data and converts it into a One-Hot Encoded DataFrame.
    """
    print(f"Loading data from {file_path}...")
    df = pd.read_csv(file_path)

    # Drop empty rows and split comma-separated items into lists
    transactions = df['Items'].dropna().apply(lambda x: [item.strip() for item in str(x).split(',')]).tolist()

    # Initialize the TransactionEncoder
    te = TransactionEncoder()
    te_ary = te.fit(transactions).transform(transactions)

    # Create the final encoded DataFrame
    df_encoded = pd.DataFrame(te_ary, columns=te.columns_)
    print(f"Data encoded successfully. Matrix shape: {df_encoded.shape}")

    return df_encoded