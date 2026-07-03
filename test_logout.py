from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://fitness-tracker-website-beta.vercel.app")

driver.find_element(By.ID,"email").send_keys(
    "student123@gmail.com"
)

driver.find_element(By.ID,"password").send_keys(
    "123456"
)

driver.find_element(By.ID,"btn-login").click()

time.sleep(5)

driver.find_element(
    By.ID,
    "btn-logout"
).click()

time.sleep(3)

if "Login" in driver.page_source:
    print("PASS")
else:
    print("FAIL")

driver.quit()