# Demoblaze Selenium 自动化测试

> 对 Demoblaze 电商平台的 Selenium 自动化脚本合集，每行代码都有中文注释，适合初学者。

---

## 脚本清单

| 脚本 | 测试内容 |
|------|---------|
| test_register.py | 注册新用户，验证注册成功 |
| test_login.py | 注册 → 登录，验证用户名显示 |
| test_cart.py | 添加商品到购物车，验证弹窗提示 |
| test_order.py | 加购 → 填单 → 提交，验证下单成功 |
| test_category.py | 切换 Phones/Laptops/Monitors 分类 |
| test_delete_cart.py | 加购 → 删除，验证购物车清空 |

---

## 运行方式

```bash
# 安装依赖
pip install -r requirements.txt

# 运行单个脚本
python test_register.py
python test_login.py
python test_cart.py
# ...以此类推
```

---

## 环境

| 环境 | 版本 |
|------|------|
| OS | Windows 11 |
| Browser | Microsoft Edge |
| Python | 3.13 |
| Selenium | 4.44 |
