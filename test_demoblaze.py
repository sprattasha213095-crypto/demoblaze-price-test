from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.demoblaze.com/")
time.sleep(2)

driver.find_element(By.LINK_TEXT, "Phones").click()
time.sleep(2)

products = driver.find_elements(By.CLASS_NAME, "card-title")

for product in products:
    if "HTC One M9" in product.text:
        product.click()
        break

time.sleep(2)

price = driver.find_element(By.CLASS_NAME, "price-container").text
print("Price:", price)

if "$700" in price:
    print("TEST PASSED")
else:
    print("TEST FAILED")

driver.quit()