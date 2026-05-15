"""
删除购物车商品测试
1. 打开浏览器
2. 添加一个商品到购物车
3. 进入购物车
4. 删除商品
5. 验证购物车为空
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
alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
print(f"加购提示: {alert.text}")
alert.accept()
time.sleep(1)

# === 5. 点击导航栏 Cart（定位方式：#cartur） ===
driver.find_element(By.CSS_SELECTOR, "#cartur").click()
time.sleep(2)

# === 6. 获取当前商品数量 ===
cart_rows = driver.find_elements(By.CSS_SELECTOR, "#tbodyid tr")
print(f"删除前购物车商品数: {len(cart_rows)}")

if len(cart_rows) > 0:
    # === 7. 点击 Delete 链接（定位方式：td a） ===
    # 购物车表格里每行最后一个单元格是 Delete 链接
    delete_link = driver.find_element(By.CSS_SELECTOR, "#tbodyid tr td a")
    delete_link.click()
    time.sleep(2)

    # === 8. 验证删除后商品数量 ===
    cart_rows = driver.find_elements(By.CSS_SELECTOR, "#tbodyid tr")
    print(f"删除后购物车商品数: {len(cart_rows)}")

    if len(cart_rows) == 0:
        print("购物车已清空，删除成功！")
    else:
        print("购物车还有商品")
else:
    print("购物车本来就是空的")

# === 9. 关闭浏览器 ===
time.sleep(2)
driver.quit()
