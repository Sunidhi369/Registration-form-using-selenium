from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("file:///C:/Users/Sunidhi/OneDrive/Desktop/Symbiosis Registration Form/index.html")

driver.find_element(By.ID,"name").send_keys("Sunidhi")

driver.find_element(By.ID,"email").send_keys("sunidhi@gmail.com")

driver.find_element(By.ID,"password").send_keys("123456")

driver.find_element(By.ID,"confirmPassword").send_keys("123456")

driver.find_element(By.ID,"course").send_keys("BTech")

time.sleep(2)

driver.find_element(By.TAG_NAME,"button").click()

time.sleep(5)

driver.quit()