import pandas as pd
import numpy as np

def run_analysis():
    # 1. load the cleaned data from CSV file
    print("Reading the cleaned CSV file...")
    df = pd.read_csv('data/trends_clean.csv')

    if df.empty:
        print("Error: The CSV file is empty. Please run Task 20 first.")
        return
    
    # 2. Convert DataFrame columns into Numpy Arrays for better performance
    # We are picking 'score' and 'num_comments' specifically
    scores_array = np.array(df['score'])
    comments_array = np.array(df['num_comments'])

    # 3. Perform basic statistical analysis using NumPy functions
    # np.mean() calculate the average
    # np.max() find the highest value
    # np.sum() calculate the total sum
    average_upvotes = np.mean(scores_array)
    highest_upvotes = np.max(scores_array)
    total_comments = np.sum(comments_array)


    # 4. Find the position (index) of the most popular story
    # np.argmax() returns the index of the maximum value in the array
    top_story_index = np.argmax(scores_array)

    # Use .iloc to fetch the specific row details based on the top index
    top_title = df.iloc[top_story_index]['title']
    top_author = df.iloc[top_story_index]['author']

    # 5. Display the final analysis report on the terminal
    print("\n" + "=" * 45)
    print("        TRENDPULSE DATA ANALYSIS REPORT")
    print("=" * 45)
    print(f"Total Stories Processed  : {len(df)}")
    print(f"Average Upvotes (Score)  : {average_upvotes:.2f}")
    print(f"Highest Upvotes Recorded : {highest_upvotes}")
    print(f"Total User Comments      : {total_comments}")
    print("-" * 45)
    print(f"MOST TRENDING STORY      : {top_title}")
    print(f"AUTHOR                   : {top_author}")

if __name__ == "__main__":
    run_analysis() 