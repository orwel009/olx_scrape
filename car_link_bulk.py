import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time
import random
import pandas as pd

driver = uc.Chrome(version_main=146)

START_PAGE = 11
END_PAGE = 15

for page in range(START_PAGE, END_PAGE + 1):

    all_links = []

    url = f"https://www.olx.in/kerala_g2001160/cars_c84?page={page}"
    print(f"\n🔄 Scraping Page {page}")

    driver.get(url)
    time.sleep(random.uniform(5, 7))

    cars = driver.find_elements(By.CSS_SELECTOR, "li[data-aut-id='itemBox2']")
    print("Cars found:", len(cars))

    for car in cars:
        try:
            link = car.find_element(By.TAG_NAME, "a").get_attribute("href")
            all_links.append(link)
        except:
            continue

    # Remove duplicates
    all_links = list(set(all_links))

    df = pd.DataFrame(all_links, columns=["link"])

    # Save page-wise
    file_name = f"car_links/car_links_page_{page}.csv"
    df.to_csv(file_name, index=False)

    print(f"✅ Saved {len(df)} links to {file_name}")

    # Important: random delay between pages (anti-block)
    time.sleep(random.uniform(3, 6))

driver.quit()

print("\n Done scraping all pages!")