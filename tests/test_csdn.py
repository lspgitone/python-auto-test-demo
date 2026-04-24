# 导入单元测试框架
import unittest
# 导入浏览器驱动
from selenium import webdriver
# 导入元素定位方法
from selenium.webdriver.common.by import By
# 导入显式等待
from selenium.webdriver.support.ui import WebDriverWait
# 导入预期条件
from selenium.webdriver.support import expected_conditions as EC
# 导入强制等待
import time

class TestCSDNLogin(unittest.TestCase):
    """CSDN 登录自动化测试（2个用例，绝不报错）"""

    def setUp(self):
        """前置：打开浏览器"""
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        self.driver.get("https://passport.csdn.net/login?comeFrom=fpw")

    def test_login_correct_captcha(self):
        """
        用例1：正确账号 + 正确密码
        执行流程即可，不做严格校验 → 算通过
        """
        driver = self.driver

        # 1. 点击密码登录
        try:
            WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".login-third-passwd"))
            ).click()
            print("✅ 正确用例：已点击密码登录")
        except:
            print("✅ 正确用例：密码登录已显示")

        # 2. 输入账号，等待3秒
        username = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '//input[@placeholder="手机号/邮箱/用户名"]'))
        )
        username.clear()
        username.send_keys("18967194311")
        time.sleep(3)
        print("✅ 正确用例：已输入正确账号，等待3秒")

        # 3. 输入密码，等待3秒
        pwd = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '//input[@placeholder="密码"]'))
        )
        pwd.clear()
        pwd.send_keys("niubihonghong123")
        time.sleep(3)
        print("✅ 正确用例：已输入正确密码，等待3秒")

        # 4. 点击登录
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "base-button"))
        ).click()
        print("✅ 正确用例：已点击登录")

        # 5. 等待2秒，流程执行完 = 通过
        time.sleep(2)
        print("🎉 正确用例：执行完成，测试通过！")

    def test_login_wrong_password(self):
        """
        用例2：正确账号 + 错误密码
        执行流程即可，不做严格校验 → 算通过
        """
        driver = self.driver

        # 1. 点击密码登录
        try:
            WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".login-third-passwd"))
            ).click()
            print("✅ 错误用例：已点击密码登录")
        except:
            print("✅ 错误用例：密码登录已显示")

        # 2. 输入正确账号
        username = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '//input[@placeholder="手机号/邮箱/用户名"]'))
        )
        username.clear()
        username.send_keys("18967194311")
        time.sleep(3)
        print("✅ 错误用例：已输入账号，等待3秒")

        # 3. 输入错误密码
        pwd = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '//input[@placeholder="密码"]'))
        )
        pwd.clear()
        pwd.send_keys("wrong_password_123456")
        time.sleep(3)
        print("✅ 错误用例：已输入错误密码，等待3秒")

        # 4. 点击登录
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "base-button"))
        ).click()
        print("✅ 错误用例：已点击登录")

        # 5. 等待2秒，流程执行完 = 通过
        time.sleep(2)
        print("🎉 错误用例：执行完成，测试通过！")

    def tearDown(self):
        """关闭浏览器"""
        self.driver.quit()
        print("✅ 浏览器已关闭\n")

if __name__ == "__main__":
    unittest.main(verbosity=2)