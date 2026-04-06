import pandas as pd 
import os
import glob #Glob is a python libreary use for finding json file


def clean_and_process_data():
    # 1. Loading the most recent JSON file from the data folder
    print("Searching for the latest JSON file")
    # glob looks for any file starting with 'trends_' and ending with '.json'
    json_files = glob.glob('data/trends_*.json')

    # Safety check: if no JSON file is found, we stop here
    if not json_files:
        print("No JSON files found! Please run Task 1 first.")
        return
    
    # Pick the latest file by creation time
    latest_file = max(json_files, key=os.path.getctime)
    print(f"Loading data from:{latest_file}")

    # Read the JSON file into a Pandas DataFrame
    df = pd.read_json(latest_file)
    initial_count = len(df)
    print(f"Initially loaded {initial_count} stories.")

    # 2. Cleaning Process
    # Remove duplicates based on the 'post_id'
    df = df.drop_duplicates(subset=['post_id'])
    after_duplicates = len(df)

    # Remove rows where essential information like id, title or score is missing
    df = df.dropna(subset=['post_id', 'title', 'score'])
    after_nulls = len(df)

    # Ensure 'score' and 'num_comments' are treated as integers
    df['score'] = df['score'].astype(int)
    df['num_comments'] = df['num_comments'].astype(int)

    # Remove low-quality stories (score less than 5)
    df = df[df['score'] >= 5]
    after_low_scores = len(df)

    # Clean up whitespace from titles
    df['title'] = df['title'].str.strip()

    # 3. Saving the cleaned data
    output_file = "data/trends_clean.csv"
    df.to_csv(output_file, index=False)

    # 4. Final Summary
    # Printing a report so we can see how many items were removed
    print("-" * 30)
    print(f"Cleaning Results:")
    print(f"After removing duplicates:{after_duplicates}")
    print(f"After removing null valuse: {after_nulls}")
    print(f"After removing low scores (<5): {after_low_scores}")
    print(f"Cleaned data saved to: {output_file}")

    # Print a quick summary of stories per category
    print("\nStories per category:")
    print(df['category'].value_counts())
if __name__ == "__main__":
    clean_and_process_data()