import pandas as pd
import matplotlib.pyplot as plt
import os

def create_final_dashboard():
    # --- Step 1: Loading our hard-earned data ---
    # We use 'trends_analysed.csv' because it has all the extra columns 
    # like 'is_popular' and 'engagement' from Task 3.
    print("Loading the analysed data for the final dashboard...")
    file_path = 'data/trends_analysed.csv'
    
    if not os.path.exists(file_path):
        print("Wait! The analysed CSV is missing. Run Task 3 first!")
        return
        
    df = pd.read_csv(file_path)

    # Making sure we have a folder to save our beautiful charts
    if not os.path.exists('outputs'):
        os.makedirs('outputs')
        print("Created 'outputs' folder.")

    # --- Step 2: Setting up the Dashboard Grid ---
    # We are creating a 2x2 grid so all 4 charts fit on one screen (Bonus Requirement)
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('TrendPulse: HackerNews Analytics Dashboard', fontsize=22, fontweight='bold', color='darkblue')

    # --- CHART 1: Top 10 Stories (Horizontal Bar) ---
    top_10 = df.nlargest(10, 'score')
    axes[0, 0].barh(top_10['title'].str[:35] + '...', top_10['score'], color='orange', edgecolor='black')
    axes[0, 0].set_title('Top 10 Most Viral Stories (By Score)', fontweight='bold')
    axes[0, 0].set_xlabel('Upvote Score')
    axes[0, 0].invert_yaxis() # This puts the #1 story at the very top

    # --- CHART 2: Category Distribution (Vertical Bar) ---
    # Showing how many stories we found in each topic like Tech, Science, etc.
    cat_counts = df['category'].value_counts()
    axes[0, 1].bar(cat_counts.index, cat_counts.values, color='skyblue', edgecolor='black')
    axes[0, 1].set_title('Stories Count per Category', fontweight='bold')
    axes[0, 1].set_ylabel('Number of Stories')
    axes[0, 1].tick_params(axis='x', rotation=25) # Tilting names so they don't overlap

    # --- CHART 3: Popularity Scatter Plot (Colored) ---
    # Requirement: Different colors for Popular (Red) vs Normal (Gray) stories.
    popular_ones = df[df['is_popular'] == True]
    normal_ones = df[df['is_popular'] == False]
    
    axes[1, 0].scatter(normal_ones['score'], normal_ones['num_comments'], color='gray', label='Normal', alpha=0.4)
    axes[1, 0].scatter(popular_ones['score'], popular_ones['num_comments'], color='red', label='Popular', alpha=0.8, s=100)
    
    axes[1, 0].set_title('Engagement: Score vs Comments', fontweight='bold')
    axes[1, 0].set_xlabel('Upvote Score')
    axes[1, 0].set_ylabel('Number of Comments')
    axes[1, 0].legend() # Shows what Red and Gray colors mean
    axes[1, 0].grid(True, linestyle='--', alpha=0.5)

    # --- CHART 4: Key Analysis Summary (Text Box) ---
    # Instead of a 4th graph, we show a professional summary box for better 'Dashboard' feel.
    axes[1, 1].axis('off') # Hiding the grid lines for this section
    
    # Calculating some quick numbers to show off our analysis skills
    summary_text = (
        f"📊 --- ANALYSIS SUMMARY ---\n\n"
        f"Total Stories Processed : {len(df)}\n"
        f"Average Story Score     : {df['score'].mean():.1f}\n"
        f"Most Popular Category   : {cat_counts.idxmax()}\n"
        f"Total User Engagement   : {df['num_comments'].sum()} comments\n"
        f"Viral Stories Highlighted : {len(popular_ones)}"
    )
    
    # Adding the text box in the middle of the bottom-right section
    axes[1, 1].text(0.5, 0.5, summary_text, ha='center', va='center', fontsize=14, 
                    fontweight='bold', color='darkred',
                    bbox=dict(facecolor='lightyellow', alpha=0.7, boxstyle='round,pad=1'))
    axes[1, 1].set_title('Key Performance Indicators (KPIs)', fontweight='bold')

    # --- Step 3: Final Touches & Saving ---
    plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Adjusting space for the main title
    plt.savefig('outputs/combined_dashboard.png')
    print("Success! Dashboard saved as 'outputs/combined_dashboard.png'")
    
    # This will open a window showing your beautiful work!
    plt.show()

if __name__ == "__main__":
    create_final_dashboard()