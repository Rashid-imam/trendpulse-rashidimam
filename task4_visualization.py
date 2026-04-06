import pandas as pd
import matplotlib.pyplot as plt
import os

def create_charts():
    # 1. Load the cleaned data from Task 2
    # We are reading the CSV file to get tha data for plotting
    print("Reading data from trends_clean.csv...")
    df = pd.read_csv('data/trends_clean.csv')

    if df.empty:
        print("No data found! Please run Task 2 first.")
        return
    
    # 2. Prepare data for the Bar Chart
    # We count how many stories are in each category (Tech, Sports, etc.)
    category_counts = df['category'].value_counts()

    # 3. Setting up the Chart Window
    # plt.figure creates the blank paper for our drawing
    plt.figure(figsize=(10, 6)) # Size is 10 units wide and 6 units high

    # 4. Creating the Bar Chart
    # 'kind=bar' tells Python to make vertical bars
    category_counts.plot(kind='bar', color='teal', edgecolor='black')

    # 5. Adding Labels and Title (The "Information" part)
    # Without these, people won't know what graph is about
    plt.title('Trending News Categories on HackerNews', fontsize=16)
    plt.xlabel('Category Name', fontsize=12)
    plt.ylabel('Number of Stories', fontsize=12)

    # Rotating the category names a bit so they don't overlap
    plt.xticks(rotation=45)

    # 6. Saving the chart as image file
    # We create a 'plots' folder first if it's not there
    if not os.path.exists('plots'):
        os.makedirs('plots')

    plt.savefig('plots/category_chart.png')
    print("Success! Your chart is saved in the 'plots' folder.")

    # 7. Final Step: Show the chart on the screen
    # This will open a new window with our graph
    plt.show()

if __name__ == "__main__":
    create_charts()