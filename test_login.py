from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

driver = webdriver.Chrome()

driver.get("https://fitness-tracker-website-beta.vercel.app")

time.sleep(3)

email = driver.find_element(By.ID, "email")
password = driver.find_element(By.ID, "password")
login = driver.find_element(By.ID, "btn-login")

email.send_keys("ishrat@gmail.com")
password.send_keys("ishrat123@")

login.click()

print("PASS")

time.sleep(5)
driver.quit()