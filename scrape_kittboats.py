import time
import datetime
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException

def scrape_kittboats():
    url = "https://kittboats.com/lodki-s-naduvnym-dnom-nizkogo-davleni/"
    
    chrome_options = Options()
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        print(f"Opening {url}...")
        driver.get(url)
        wait = WebDriverWait(driver, 10)

        # Step 1: Load all products
        while True:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)

            try:
                more_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "product__more")))
                print("Clicking 'Show more' button...")
                driver.execute_script("arguments[0].scrollIntoView(true);", more_button)
                time.sleep(1)
                more_button.click()
                time.sleep(3)
            except (TimeoutException, ElementClickInterceptedException):
                print("All products loaded.")
                break

        # Step 2: Extract links and save to kitboats.txt
        product_elements = driver.find_elements(By.CSS_SELECTOR, "a.woocommerce-LoopProduct-link.woocommerce-loop-product__link")
        links = list(set([el.get_attribute("href") for el in product_elements if el.get_attribute("href")]))
        
        print(f"Found {len(links)} links. Saving to kitboats.txt...")
        with open("kitboats.txt", "w", encoding="utf-8") as f:
            for link in links:
                f.write(link + "\n")

        # Step 3: Visit each link and get Name/Price
        results = []
        now = datetime.datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        filename_date = now.strftime("%d,%m") # Format requested: 23,02
        
        for i, link in enumerate(links):
            print(f"[{i+1}/{len(links)}] Scraping: {link}")
            driver.get(link)
            
            try:
                # Get Title
                title_el = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "product_title")))
                name = title_el.text.strip()
                
                # Get Price
                price_el = driver.find_element(By.CSS_SELECTOR, "span.woocommerce-Price-amount.amount")
                price = price_el.text.strip()
                
                results.append({
                    "Date": date_str,
                    "Name": name,
                    "Price": price,
                    "Link": link
                })
            except Exception as e:
                print(f"Failed to scrape {link}: {e}")

        # Step 4: Save to Excel with date in filename
        if results:
            df = pd.DataFrame(results)
            output_file = f"price.kittboats{filename_date}.xlsx"
            df.to_excel(output_file, index=False)
            print(f"Data saved to {output_file}")

    finally:
        driver.quit()

if __name__ == "__main__":
    scrape_kittboats()
