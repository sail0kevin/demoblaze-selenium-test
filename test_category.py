"""
分类筛选测试
1. 打开浏览器
2. 分别点击 Phones / Laptops / Monitors 分类
3. 验证每个分类下都有商品显示
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# === 1. 打开浏览器（Edge） ===
driver = webdriver.Edge()
driver.maximize_window()
driver.implicitly_wait(5)

# === 2. 打开 Demoblaze 首页 ===
driver.get("https://www.demoblaze.com")
time.sleep(2)

# === 3. 点击 Phones 分类（定位方式：a.list-group-item） ===
# 页面上有多个 a.list-group-item，第2个是 Phones
category_links = driver.find_elements(By.CSS_SELECTOR, "a.list-group-item")
category_links[1].click()  # 第2个 = Phones
time.sleep(2)

# 检查商品是否显示（定位方式：.card-title a）
products = driver.find_elements(By.CSS_SELECTOR, ".card-title a")
print(f"Phones 分类下商品数量: {len(products)}")

if len(products) > 0:
    print(f"第一个商品: {products[0].text}")
else:
    print("Phones 分类没有商品显示")

# === 4. 点击 Laptops 分类（定位方式：同上，第3个） ===
category_links = driver.find_elements(By.CSS_SELECTOR, "a.list-group-item")
category_links[2].click()  # 第3个 = Laptops
time.sleep(2)

products = driver.find_elements(By.CSS_SELECTOR, ".card-title a")
print(f"Laptops 分类下商品数量: {len(products)}")

if len(products) > 0:
    print(f"第一个商品: {products[0].text}")

# === 5. 点击 Monitors 分类（定位方式：同上，第4个） ===
category_links = driver.find_elements(By.CSS_SELECTOR, "a.list-group-item")
category_links[3].click()  # 第4个 = Monitors
time.sleep(2)

products = driver.find_elements(By.CSS_SELECTOR, ".card-title a")
print(f"Monitors 分类下商品数量: {len(products)}")

if len(products) > 0:
    print(f"第一个商品: {products[0].text}")

# === 6. 关闭浏览器 ===
time.sleep(2)
driver.quit()
