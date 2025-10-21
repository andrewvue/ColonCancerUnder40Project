#Initial script for my web application about Early Cases of Colorectal Cancer
#This python script is to scrape news articles about individuals with colorectal cancer under the age of 40
#python
import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

# Step 1: Function to fetch news articles related to colorectal cancer
def fetch_news():
    url = "https://news.google.com/search?q=colorectal+cancer+under+40&hl=en-US&gl=US&ceid=US%3Aen"
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print("Failed to retrieve the web page")
        return []
    
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Step 2: Parse the news article titles, links, and summaries
    articles = []
    for article in soup.find_all('article'):
        title_tag = article.find('h3')
        if title_tag:
            title = title_tag.text.strip()
            link = article.find('a')['href']
            link = "https://news.google.com" + link  # To form the full URL
            
            # Extract the description (if any)
            summary_tag = article.find('span', class_='xBbh9')
            summary = summary_tag.text.strip() if summary_tag else "No description available."
            
            # Check if it's relevant to people under 40
            if re.search(r"under 40|young|below 40|<40", summary, re.IGNORECASE):
                articles.append({
                    "title": title,
                    "link": link,
                    "summary": summary
                })
    
    return articles

# Step 3: Function to save the data into a CSV file
def save_to_csv(articles):
    if not articles:
        print("No relevant articles found.")
        return

    # Creating a DataFrame to save articles into a CSV file
    df = pd.DataFrame(articles)
    df.to_csv('colorectal_cancer_under_40.csv', index=False)
    print("Saved to 'colorectal_cancer_under_40.csv'")

# Step 4: Main execution
if __name__ == "__main__":
    print("Fetching articles related to colorectal cancer for people under 40...")
    articles = fetch_news()
    save_to_csv(articles)