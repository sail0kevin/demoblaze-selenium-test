"""
注册功能测试
1. 打开浏览器
2. 点击注册
3. 输入用户名和密码
4. 点击注册按钮
5. 验证注册成功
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
# 生成随机用户名，避免重复
username = f"reg_{random.randint(10000, 99999)}"

# 输入用户名（定位方式：#sign-username）
driver.find_element(By.CSS_SELECTOR, "#sign-username").send_keys(username)
# 输入密码（定位方式：#sign-password）
driver.find_element(By.CSS_SELECTOR, "#sign-password").send_keys("123456")
# 点击注册按钮（定位方式：#signInModal .btn-primary）
driver.find_element(By.CSS_SELECTOR, "#signInModal .btn-primary").click()

# === 5. 获取注册结果弹窗 ===
try:
    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    result = alert.text
    print(f"注册结果: {result}")
    if "successful" in result.lower():
        print("注册成功！")
    else:
        print(f"注册失败: {result}")
    alert.accept()
except:
    print("注册失败：没有弹窗提示")

# === 6. 关闭浏览器 ===
time.sleep(1)
driver.quit()
