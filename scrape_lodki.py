import requests
from bs4 import BeautifulSoup

def scrape_links():
    url = "https://lodki-lodki.ru/catalog/lodki-po-proizvoditelju"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find all elements with class 'item_categories_list'
        # Based on the request, these are likely <a> tags or containers with <a> tags
        elements = soup.find_all(class_='item_categories_list')
        
        links = []
        for element in elements:
            # If the element itself is an <a> tag
            if element.name == 'a' and element.get('href'):
                links.append(element.get('href'))
            else:
                # If the element contains <a> tags
                for a in element.find_all('a', href=True):
                    links.append(a['href'])
        
        # Remove duplicates and ensure absolute URLs if necessary
        base_url = "https://lodki-lodki.ru"
        full_links = []
        for link in links:
            if link.startswith('/'):
                full_links.append(base_url + link)
            elif link.startswith('http'):
                full_links.append(link)
            else:
                full_links.append(base_url + '/' + link)
        
        # Remove duplicates while preserving order
        unique_links = list(dict.fromkeys(full_links))
        
        with open('lodki-lodki-link.txt', 'w', encoding='utf-8') as f:
            for link in unique_links:
                f.write(link + '\n')
        
        print(f"Successfully saved {len(unique_links)} links to lodki-lodki-link.txt")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    scrape_links()
