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

driver.find_element(By.ID,"btn-signup").click()

print("Signup Executed")

time.sleep(10)

driver.quit()