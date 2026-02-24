import requests
from bs4 import BeautifulSoup
import xlwt
from datetime import datetime
import time

def scrape_products():
    # Read links from file
    try:
        with open('lodki-lodki-link.txt', 'r', encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("Error: lodki-lodki-link.txt not found.")
        return

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    data = []
    current_date = datetime.now().strftime("%Y-%m-%d")
    
    for url in urls:
        print(f"Scraping: {url}")
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Find product containers
            # Based on user description: product_name class (span inside div) and price class
            # We'll look for elements that likely contain both
            products = soup.find_all('div', class_='product_item') # Common pattern, adjusting based on description
            
            # If 'product_item' doesn't exist, we'll search for the specific classes directly
            if not products:
                # Fallback: find all divs that contain a span with class product_name
                product_names = soup.find_all('div', class_='product_name')
                for pn_div in product_names:
                    name_span = pn_div.find('span')
                    name = name_span.text.strip() if name_span else pn_div.text.strip()
                    
                    # Try to find the price in the same parent or sibling
                    parent = pn_div.find_parent()
                    price_elem = parent.find(class_='price') if parent else None
                    price = price_elem.text.strip() if price_elem else "N/A"
                    
                    # Try to find the link
                    link_elem = parent.find('a', href=True) if parent else None
                    link = link_elem['href'] if link_elem else url
                    if link.startswith('/'):
                        link = "https://lodki-lodki.ru" + link
                        
                    data.append([current_date, name, price, link])
            else:
                for product in products:
                    name_div = product.find('div', class_='product_name')
                    name_span = name_div.find('span') if name_div else None
                    name = name_span.text.strip() if name_span else (name_div.text.strip() if name_div else "N/A")
                    
                    price_elem = product.find(class_='price')
                    price = price_elem.text.strip() if price_elem else "N/A"
                    
                    link_elem = product.find('a', href=True)
                    link = link_elem['href'] if link_elem else url
                    if link.startswith('/'):
                        link = "https://lodki-lodki.ru" + link
                        
                    data.append([current_date, name, price, link])
            
            # Be polite to the server
            time.sleep(1)
            
        except Exception as e:
            print(f"Error scraping {url}: {e}")

    # Save to XLS
    if data:
        workbook = xlwt.Workbook(encoding='utf-8')
        sheet = workbook.add_sheet('Prices')
        
        headers_row = ['Date', 'Name', 'Price', 'Link']
        for col, header in enumerate(headers_row):
            sheet.write(0, col, header)
            
        for row_idx, row_data in enumerate(data, start=1):
            for col_idx, cell_value in enumerate(row_data):
                sheet.write(row_idx, col_idx, cell_value)
                
        filename = f"price-lodki-{current_date}.xls"
        workbook.save(filename)
        print(f"Successfully saved {len(data)} items to {filename}")
    else:
        print("No data collected.")

if __name__ == "__main__":
    scrape_products()
