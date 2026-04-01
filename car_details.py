import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time
import random
import re

driver = uc.Chrome(version_main=146)

url = "https://www.olx.in/item/cars-c84-used-hyundai-i10-in-palakkad-kerala-iid-1838556075"
driver.get(url)

time.sleep(random.uniform(5, 7))

car = {}

# 🔹 Title (name + year)
try:
    title = driver.find_element(By.CSS_SELECTOR, "h1[data-aut-id='itemTitle']").text
    car["title"] = title

    # Extract year from title
    year_match = re.search(r"\b(20\d{2})\b", title)
    car["year"] = year_match.group(0) if year_match else None

except:
    car["title"] = None
    car["year"] = None


# 🔹 Model / Variant (BxCeR class)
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


driver.quit()

print(car)