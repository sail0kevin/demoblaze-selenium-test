"""
下单功能测试
1. 打开浏览器
2. 添加商品到购物车
3. 进入购物车页面
4. 点击下单按钮
5. 填写订单信息
6. 提交订单
7. 验证下单成功
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# === 1. 打开浏览器（Edge） ===
driver = webdriver.Edge()
driver.maximize_window()
driver.implicitly_wait(5)

# === 2. 打开 Demoblaze 首页 ===
driver.get("https://www.demoblaze.com")
time.sleep(2)

# === 3. 点击第一个商品（定位方式：.card-title a） ===
driver.find_element(By.CSS_SELECTOR, ".card-title a").click()
time.sleep(2)

# === 4. 加入购物车（定位方式：a.btn-success） ===
driver.find_element(By.CSS_SELECTOR, "a.btn-success").click()

# 处理弹窗
time.sleep(1)
try:
    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    print(f"加购提示: {alert.text}")
    alert.accept()
except:
    print("加购失败：没有弹窗")
    driver.quit()

# === 5. 点击导航栏 Cart（定位方式：#cartur） ===
driver.find_element(By.CSS_SELECTOR, "#cartur").click()
time.sleep(2)

# === 6. 点击 Place Order（定位方式：.btn-success） ===
driver.find_element(By.CSS_SELECTOR, ".btn-success").click()
time.sleep(1)

# === 7. 填写订单信息 ===
driver.find_element(By.CSS_SELECTOR, "#name").send_keys("Kevin")
driver.find_element(By.CSS_SELECTOR, "#country").send_keys("China")
driver.find_element(By.CSS_SELECTOR, "#city").send_keys("Shanghai")
driver.find_element(By.CSS_SELECTOR, "#card").send_keys("4111111111111111")
driver.find_element(By.CSS_SELECTOR, "#month").send_keys("12")
driver.find_element(By.CSS_SELECTOR, "#year").send_keys("2028")
driver.find_element(By.CSS_SELECTOR, "#orderModal .btn-primary").click()

# === 8. 验证下单成功 ===
time.sleep(2)
try:
    confirm = driver.find_element(By.CSS_SELECTOR, ".sweet-alert h2").text
    print(f"下单结果: {confirm}")
    if "Thank you" in confirm:
        print("下单成功！")
except Exception as e:
    print(f"下单验证失败: {e}")

# === 9. 关闭浏览器 ===
time.sleep(1)
driver.quit()
