import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. Define the target URL (Replace with a simple, static site if needed)
TARGET_URL = "http://books.toscrape.com/"  # A standard practice site for scraping practice

def fetch_html(url):
    """Fetches the HTML content from the given URL."""
    try:
        response = requests.get(url)
        response.raise_for_status() # Raise an exception for bad status codes (4xx or 5xx)
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return None

def parse_book_titles(html_content):
    """Parses the HTML and extracts book titles."""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # 2. Identify the correct HTML tag and class for the book titles
    # For books.toscrape.com, titles are often in 'h3' tags.
    title_tags = soup.find_all('h3') 
    
    titles = []
    for tag in title_tags:
        # Titles are usually stored in the 'title' attribute of the nested 'a' tag
        if tag.a and 'title' in tag.a.attrs:
            titles.append(tag.a['title'])
    return titles

def analyze_data(titles):
...     """Analyzes the list of titles to generate a report."""
...     if not titles:
...         return "No titles found for analysis."
...         
...     # Create a DataFrame for easy analysis
...     df = pd.DataFrame({'Title': titles})
...     df['Length'] = df['Title'].apply(len)
...     
...     # Calculate the key metrics
...     total_books = len(df)
...     average_length = df['Length'].mean()
...     longest_title = df.loc[df['Length'].idxmax(), 'Title']
...     shortest_title = df.loc[df['Length'].idxmin(), 'Title']
... 
...     report = f"""
...     --- Analysis Report ---
...     Total Books Scraped: {total_books}
...     Average Title Length: {average_length:.2f} characters
...     Longest Title: "{longest_title}" ({len(longest_title)} characters)
...     Shortest Title: "{shortest_title}" ({len(shortest_title)} characters)
...     """
...     
...     # Optional: Save the full data to a CSV
...     df.to_csv('book_data.csv', index=False)
...     
...     return report
... 
... if __name__ == "__main__":
...     print(f"Starting scrape of: {TARGET_URL}")
...     html = fetch_html(TARGET_URL)
...     
...     if html:
...         titles = parse_book_titles(html)
...         if titles:
...             print(f"Successfully scraped {len(titles)} book titles.")
...             analysis_report = analyze_data(titles)
...             print("\n" + analysis_report)
...             print("\nFull data saved to book_data.csv")
...         else:
