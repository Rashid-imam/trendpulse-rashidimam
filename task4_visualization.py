import pandas as pd
import matplotlib.pyplot as plt
import os

def create_visualizations():
    # --- Step 1: Loading the Data ---
    # We are using 'trends_analysed.csv' because it has the popularity flag 
    # and engagement scores we calculated in Task 3.
    print("Reading the analysed data file...")
    file_path = 'data/trends_analysed.csv'
    
    if not os.path.exists(file_path):
        print("Wait! 'trends_analysed.csv' is missing. Please run Task 3 first.")
        return
        
    df = pd.read_csv(file_path)

    # Creating a folder named 'outputs' to save our charts (as required)
    if not os.path.exists('outputs'):
        os.makedirs('outputs')
        print("Created 'outputs' folder for saving charts.")

    # --- CHART 1: Bar Chart (Stories per Category) ---
    # This chart helps us see which topic is most discussed on HackerNews.
    plt.figure(figsize=(10, 6))
    category_counts = df['category'].value_counts()
    
    # We use skyblue color to keep it clean and professional
    category_counts.plot(kind='bar', color='skyblue', edgecolor='black')
    
    plt.title('How many stories do we have in each category?', fontsize=14)
    plt.xlabel('Category Name', fontsize=12)
    plt.ylabel('Number of Stories', fontsize=12)
    plt.xticks(rotation=45) # Tilting names so they don't overlap
    plt.tight_layout() # Adjusts spacing automatically
    plt.savefig('outputs/category_bar_chart.png') 
    print("1. Bar chart saved in 'outputs' folder.")

    # --- CHART 2: Histogram (Distribution of Scores) ---
    # This shows the frequency of scores. Most stories usually have lower scores, 
    # while a few 'viral' ones have very high scores.
    plt.figure(figsize=(10, 6))
    plt.hist(df['score'], bins=20, color='lightgreen', edgecolor='black')
    
    plt.title('Score Distribution: How viral are these stories?', fontsize=14)
    plt.xlabel('Upvote Score Range', fontsize=12)
    plt.ylabel('Frequency (Number of Stories)', fontsize=12)
    plt.tight_layout()
    plt.savefig('outputs/score_histogram.png')
    print("2. Histogram saved in 'outputs' folder.")

    # --- CHART 3: Scatter Plot (Score vs Comments) ---
    # Here we show the relationship between Upvotes and Comments.
    # CRITICAL: Using different colors for Popular vs Normal stories.
    plt.figure(figsize=(10, 6))
    
    # Separating the data into two groups based on our analysis in Task 3
    popular_ones = df[df['is_popular'] == True]
    normal_ones = df[df['is_popular'] == False]
    
    # Plotting Normal stories in Blue and Popular ones in Red to highlight them
    plt.scatter(normal_ones['score'], normal_ones['num_comments'], 
                color='blue', label='Normal Stories', alpha=0.6, s=50)
    
    plt.scatter(popular_ones['score'], popular_ones['num_comments'], 
                color='red', label='Popular Stories (Above Average)', alpha=0.8, s=80)
    
    plt.title('Relationship: Scores vs Comments', fontsize=14)
    plt.xlabel('Upvote Score', fontsize=12)
    plt.ylabel('Number of Comments', fontsize=12)
    plt.legend() # This adds the box explaining what Red and Blue mean
    plt.grid(True, linestyle='--', alpha=0.5) # Adding a light grid for better reading
    plt.tight_layout()
    plt.savefig('outputs/popularity_scatter_plot.png')
    print("3. Scatter plot saved in 'outputs' folder.")

    # --- Final Step: Opening the Result ---
    print("\nAll tasks completed! Check the 'outputs' folder for your PNG files.")
    plt.show() # This pops up the charts on your screen

if __name__ == "__main__":
    create_visualizations()