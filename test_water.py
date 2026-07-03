from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://fitness-tracker-website-beta.vercel.app")

# Login First

driver.find_element(By.ID,"email").send_keys(
    "student123@gmail.com"
)

driver.find_element(By.ID,"password").send_keys(
    "123456"
)

driver.find_element(By.ID,"btn-login").click()

time.sleep(5)

driver.find_element(By.ID,"btn-water").click()

time.sleep(2)

water = driver.find_element(
    By.ID,
    "tv-water"
).text

print(water)

driver.quit()