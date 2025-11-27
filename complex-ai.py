import pandas as pd
from sklearn.datasets import load_iris
import os

def get_data():
    """
    Loads the Iris dataset, combines features and targets, and
    saves it as 'iris.csv' in the 'data/' directory.
    """
    # Load the built-in Iris dataset from scikit-learn
    # as_frame=True ensures the data features are returned as a DataFrame
    iris = load_iris(as_frame=True)

    # --- FIX for AttributeError: 'numpy.ndarray' object has no attribute 'to_series' ---
    # The target names array needs to be explicitly converted to a Pandas Series
    # to be concatenated with the features.

    # 1. Get the species names (strings) corresponding to the target integers
    # The result is a NumPy array of strings.
    target_names_array = iris.target_names[iris.target]

    # 2. Convert the NumPy array to a Pandas Series
    species_series = pd.Series(
        target_names_array,
        name='species',
        # Crucially, align the index with the feature data for correct concatenation
        index=iris.data.index
    )

    # 3. Concatenate features (iris.data) and the new species Series
    df = pd.concat([iris.data, species_series], axis=1)

    # Define the output directory and file path
    data_dir = 'data'
    file_path = os.path.join(data_dir, 'iris.csv')

    # Create the data directory if it doesn't exist (important for the pipeline)
    os.makedirs(data_dir, exist_ok=True)

    # Save the DataFrame to a CSV file
    df.to_csv(file_path, index=False)

    # --- FIX for UnicodeEncodeError: 'charmap' codec can't encode character... ---
    # Removed the checkmark emoji to ensure compatibility with Windows CMD/Terminal.
    print(f"Data saved successfully to: {file_path}")

if __name__ == "__main__":
    get_data()
