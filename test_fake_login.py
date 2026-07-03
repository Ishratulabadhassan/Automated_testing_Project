from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://fitness-tracker-website-beta.vercel.app")

driver.find_element(By.ID,"email").send_keys(
    "wrong@gmail.com"
)

driver.find_element(By.ID,"password").send_keys(
    "wrong123"
)

driver.find_element(By.ID,"btn-login").click()

time.sleep(5)

error = driver.find_element(
    By.ID,
    "auth-error"
).text

print(error)

driver.quit()