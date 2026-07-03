from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://fitness-tracker-website-beta.vercel.app")

title = driver.title

if "FitTrack" in title:
    print("PASS")
else:
    print("FAIL")

time.sleep(3)

driver.quit()