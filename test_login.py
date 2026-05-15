"""
登录功能测试
1. 打开浏览器
2. 先注册一个新用户
3. 用该用户登录
4. 验证登录成功
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random

# === 1. 打开浏览器（Edge） ===
driver = webdriver.Edge()
driver.maximize_window()
driver.implicitly_wait(5)

# === 2. 打开 Demoblaze 首页 ===
driver.get("https://www.demoblaze.com")
time.sleep(2)

# === 3. 点击注册按钮（定位方式：#signin2） ===
# 用 JS 点击，避免被轮播图挡住
btn = driver.find_element(By.CSS_SELECTOR, "#signin2")
driver.execute_script("arguments[0].click();", btn)
time.sleep(1)

# === 4. 输入注册信息 ===
username = f"test_{random.randint(10000, 99999)}"
password = "123456"

driver.find_element(By.CSS_SELECTOR, "#sign-username").send_keys(username)
driver.find_element(By.CSS_SELECTOR, "#sign-password").send_keys(password)
driver.find_element(By.CSS_SELECTOR, "#signInModal .btn-primary").click()

# === 5. 处理注册弹窗 ===
alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
print(f"注册提示: {alert.text}")
alert.accept()
time.sleep(1)

# === 6. 点击登录按钮（定位方式：#login2） ===
btn = driver.find_element(By.CSS_SELECTOR, "#login2")
driver.execute_script("arguments[0].click();", btn)
time.sleep(1)

# === 7. 输入登录信息 ===
driver.find_element(By.CSS_SELECTOR, "#loginusername").send_keys(username)
driver.find_element(By.CSS_SELECTOR, "#loginpassword").send_keys(password)
driver.find_element(By.CSS_SELECTOR, "#logInModal .btn-primary").click()

# === 8. 验证登录成功 ===
time.sleep(2)
try:
    user_text = driver.find_element(By.CSS_SELECTOR, "#nameofuser").text
    if "Welcome" in user_text:
        print(f"登录成功！显示: {user_text}")
    else:
        print(f"登录失败，显示: {user_text}")
except Exception as e:
    print(f"登录验证失败: {e}")

# === 9. 关闭浏览器 ===
time.sleep(1)
driver.quit()
