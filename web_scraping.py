import requests         
from bs4 import BeautifulSoup 

# Try a simple subreddit page
url = "https://old.reddit.com/r/python"  # old.reddit is easier to scrape

try:
    print("Getting Reddit page...")
    response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
    
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Let's see what we got
    print("Page title:", soup.find('title').text)
    
    # Find all post titles (they're in <a> tags with specific classes)
    posts = soup.find_all('a', class_='title')
    
    print(f"\nFound {len(posts)} posts:")
    for i, post in enumerate(posts[:5]):  # Show first 5 only
        print(f"{i+1}. {post.text}")
        
except Exception as e:
    print(f"Error: {e}")