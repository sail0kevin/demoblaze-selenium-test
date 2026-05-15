"""
添加购物车测试
1. 打开浏览器
2. 点击第一个商品
3. 点击"加入购物车"
4. 验证弹窗提示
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

# === 4. 点击"Add to cart"（定位方式：a.btn-success） ===
driver.find_element(By.CSS_SELECTOR, "a.btn-success").click()

# === 5. 等弹窗出现并验证 ===
time.sleep(1)
try:
    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    print(f"添加购物车提示: {alert.text}")
    alert.accept()
    print("添加购物车成功！")
except:
    print("添加购物车失败：没有弹窗提示")

# === 6. 关闭浏览器 ===
time.sleep(1)
driver.quit()
