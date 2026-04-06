import requests
import time 
import json
import os
from datetime import datetime

#--- configuration---
#Setting the user agent as required by the assignment instruction
HEADERS= {"user_agent": "TrendPulse/1.0" }

# Defined categories and their respective keywords for filtering stories
# The script will look for these words in the story titles
CATEGORIES = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
}

def fetch_data():
    # This list will act as a bucket to store all the stories we find
    all_collected_stories = []

    # First, let's get the list of top 500 story IDs from HackerNews
    print("Fetching top story IDs from HackerNews...")
    top_ids_url = "https://hacker-news.firebaseio.com/v0/topstories.json"

    try:
        # Making the first request to get only the IDs (numbers)
        ids_response = requests.get(top_ids_url, headers=HEADERS)
        if ids_response.status_code != 200:
            print("Sorry, could not fetch the story IDs.")
            return
        
        # We only need the first 500 IDs as per the task
        story_ids = ids_response.json()[:500] 
        
    except Exception as e:
        # If the internet fails here, we stop the function
        print(f"An error occurred while getting IDs: {e}")
        return
    
    # Now, we loop through each category to find relevant stories
    for category, keywords in CATEGORIES.items():
        print(f"Looking for stories related to: {category}...")
        count = 0 # Resetting the counter for every new category
        
        for s_id in story_ids:
            # We only need a maximum of 25 stories per category
            if count >= 25: 
                break
            try:
                # Getting details for each specific story ID
                item_url = f"https://hacker-news.firebaseio.com/v0/item/{s_id}.json"
                item_res = requests.get(item_url, headers=HEADERS)
                
                if item_res.status_code == 200:
                    story = item_res.json()
                    # We need the title in lowercase to make keyword matching easier
                    title = story.get('title', '').lower()

                    # Checking if any of our keywords exist in the story title
                    if any(word.lower() in title for word in keywords):
                        # Organizing the data into the format required for the JSON file
                        story_data = {
                            "post_id": story.get('id'),
                            "title": story.get('title'),
                            "category": category,
                            "score": story.get('score', 0),
                            "num_comments": story.get('descendants', 0),
                            "author": story.get('by'),
                            "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        }
                        # Add the story to our main list
                        all_collected_stories.append(story_data)
                        count += 1
            except Exception as e:
                # If one story fails, we just print a message and skip to the next one
                print(f"Skipping story {s_id} due to an error: {e}")
                continue
        
        # Mandatory 2-second break between categories to be polite to the API
        print(f"Finished {category} category. Taking a 2-second break...")
        time.sleep(2)

    # Creating the 'data' directory if it's not already there
    if not os.path.exists('data'):
        os.makedirs('data')
        
    # Formatting the filename with the current date
    file_date = datetime.now().strftime("%Y%m%d")
    filename = f"data/trends_{file_date}.json"
    
    # Saving all the gathered data into the JSON file
    with open(filename, 'w') as f:
        json.dump(all_collected_stories, f, indent=4)
        
    print("-" * 30)
    print(f"Task 1 Complete!")
    print(f"Total stories collected: {len(all_collected_stories)}")
    print(f"Data saved to: {filename}")

# This ensures the script runs only when executed directly
if __name__ == "__main__":
    fetch_data()