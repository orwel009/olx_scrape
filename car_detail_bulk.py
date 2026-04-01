import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time
import random
import pandas as pd
import re

# 🔹 Load your CSV
df_links = pd.read_csv("car_links/car_links_page_11.csv")
links = df_links["link"].tolist()

# 🔹 Setup driver
driver = uc.Chrome(version_main=146)

results = []

def scrape_car(url):
    car = {"url": url}

    try:
        driver.get(url)
        time.sleep(random.uniform(4, 7))

        # 🔹 Title + Year
        try:
            title = driver.find_element(By.CSS_SELECTOR, "h1[data-aut-id='itemTitle']").text
            car["title"] = title

            year_match = re.search(r"\b(20\d{2})\b", title)
            car["year"] = year_match.group(0) if year_match else None
        except:
            car["title"] = None
            car["year"] = None

        # 🔹 Model info
        try:
            car["model_info"] = driver.find_element(By.CSS_SELECTOR, "div.BxCeR").text
        except:
            car["model_info"] = None

        # 🔹 Fuel
        try:
            car["fuel"] = driver.find_element(By.CSS_SELECTOR, "h2[data-aut-id='itemAttribute_fuel']").text
        except:
            car["fuel"] = None

        # 🔹 KM Driven
        try:
            car["km_driven"] = driver.find_element(By.CSS_SELECTOR, "div[data-aut-id='itemAttribute_mileage']").text
        except:
            car["km_driven"] = None

        # 🔹 Transmission
        try:
            car["transmission"] = driver.find_element(By.CSS_SELECTOR, "h2[data-aut-id='itemAttribute_transmission']").text
        except:
            car["transmission"] = None

        # 🔹 Owners
        try:
            car["owners"] = driver.find_element(By.CSS_SELECTOR, "div._3VRXh").text
        except:
            car["owners"] = None

        # 🔹 Price
        try:
            car["price"] = driver.find_element(By.CSS_SELECTOR, "div[data-aut-id='itemPrice']").text
        except:
            car["price"] = None

    except Exception as e:
        print(f" Failed: {url}")

    return car


# 🔥 MAIN LOOP
for i, link in enumerate(links):

    print(f"\n Scraping {i+1}/{len(links)}")

    #  Retry logic (VERY IMPORTANT)
    for attempt in range(3):
        try:
            data = scrape_car(link)
            results.append(data)
            break
        except:
            print(f"Retry {attempt+1}")
            time.sleep(random.uniform(5, 10))

    #  Random delay (anti-ban)
    time.sleep(random.uniform(5, 9))

    # 💾 Save every 10 cars (VERY SAFE)
    if (i + 1) % 10 == 0:
        temp_df = pd.DataFrame(results)
        temp_df.to_csv(f"car_details_partial.csv", index=False)
        print(" Saved partial data")

driver.quit()

# ✅ Final save
final_df = pd.DataFrame(results)
final_df.to_csv("car_details_final_11.csv", index=False)

print("\n Scraping completed safely!")