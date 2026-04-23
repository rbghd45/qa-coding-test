from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

cart_count = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
assert cart_count == "1", f"Expected 1, got {cart_count}"

driver.find_element(By.ID, "shopping_cart_container").click()
assert "cart" in driver.current_url
assert driver.title == "Swag Labs"
time.sleep(5)  # 3초 멈춤

print("✅ 장바구니 테스트 통과")

driver.quit()