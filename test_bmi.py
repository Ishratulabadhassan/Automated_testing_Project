from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 30)

driver.get("https://fitness-tracker-website-beta.vercel.app")

wait.until(
    EC.presence_of_element_located((By.ID, "email"))
).send_keys("student123@gmail.com")

driver.find_element(By.ID, "password").send_keys("123456")
driver.find_element(By.ID, "btn-login").click()

weight = wait.until(
    EC.element_to_be_clickable((By.ID, "et-weight"))
)

weight.send_keys("70")

driver.find_element(By.ID, "et-height").send_keys("1.75")
driver.find_element(By.ID, "btn-bmi").click()

result = wait.until(
    EC.presence_of_element_located((By.ID, "tv-bmi"))
).text

print("BMI:", result)

driver.quit()