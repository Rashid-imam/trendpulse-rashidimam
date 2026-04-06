import pandas as pd
import numpy as np

def run_analysis():
    # 1. Load the cleaned data from Task 2 CSV file
    print("Reading the cleaned CSV file...")
    df = pd.read_csv('data/trends_clean.csv')

    if df.empty:
        print("Error: The CSV file is empty. Please run Task 2 first.")
        return
    
    # 2. Convert DataFrame columns into NumPy Arrays for fast calculations
    # We use NumPy because it's mathematically more efficient than standard lists
    scores_array = np.array(df['score'])
    comments_array = np.array(df['num_comments'])

    # 3. Perform statistical analysis using NumPy functions 
    # np.mean() -> Average
    # np.median() -> Middle value
    # np.std() -> Standard Deviation (how spread out the data is)
    average_upvotes = np.mean(scores_array)
    median_upvotes = np.median(scores_array)
    std_upvotes = np.std(scores_array)
    highest_upvotes = np.max(scores_array)
    total_comments = np.sum(comments_array)

    # 4. Feature Engineering: Adding new columns 
    # Engagement is the sum of scores and comments
    df['engagement'] = df['score'] + df['num_comments']
    
    # is_popular is True if the score is above average, otherwise False
    df['is_popular'] = df['score'] > average_upvotes

    # 5. Finding the top-performing story
    top_story_index = np.argmax(scores_array)
    top_title = df.iloc[top_story_index]['title']
    top_author = df.iloc[top_story_index]['author']

    # 6. Saving the final analyzed data 
    # We save this to a new file called trends_analysed.csv
    output_file = 'data/trends_analysed.csv'
    df.to_csv(output_file, index=False)
    print(f"Success: Analyzed data saved to {output_file}")

    # 7. Display the detailed analysis report
    print("\n" + "=" * 45)
    print("        TRENDPULSE DATA ANALYSIS REPORT")
    print("=" * 45)
    print(f"Total Stories Processed  : {len(df)}")
    print(f"Average Upvotes (Score)  : {average_upvotes:.2f}")
    print(f"Median Upvotes           : {median_upvotes:.2f}")
    print(f"Std Deviation (Score)    : {std_upvotes:.2f}")
    print(f"Highest Upvotes Recorded : {highest_upvotes}")
    print(f"Total User Comments      : {total_comments}")
    print("-" * 45)
    print(f"MOST TRENDING STORY      : {top_title}")
    print(f"AUTHOR                   : {top_author}")
    print("=" * 45)

if __name__ == "__main__":
    run_analysis()