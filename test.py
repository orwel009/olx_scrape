import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time

driver = uc.Chrome(version_main=146)

driver.get("https://www.olx.in/kerala_g2001160/cars_c84")

time.sleep(5)

cars = driver.find_elements(By.CSS_SELECTOR, "li[data-aut-id='itemBox2']")

print("Elements found:", len(cars))

input("Press Enter...")
driver.quit()