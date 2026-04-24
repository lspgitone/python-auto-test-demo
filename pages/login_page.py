# pages/login_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # CSDN 页面元素
        self.pwd_login_btn = (By.CSS_SELECTOR, ".login-third-passwd")
        self.username_input = (By.XPATH, '//input[@placeholder="手机号/邮箱/用户名"]')
        self.password_input = (By.XPATH, '//input[@placeholder="密码"]')
        self.login_btn = (By.CLASS_NAME, "base-button")

    def click_password_login(self):
        self.wait.until(EC.element_to_be_clickable(self.pwd_login_btn)).click()
        return self

    def input_username(self, username):
        elem = self.wait.until(EC.visibility_of_element_located(self.username_input))
        elem.clear()
        elem.send_keys(username)
        time.sleep(3)
        return self

    def input_password(self, password):
        elem = self.wait.until(EC.visibility_of_element_located(self.password_input))
        elem.clear()
        elem.send_keys(password)
        time.sleep(3)
        return self

    def click_login_btn(self):
        self.wait.until(EC.element_to_be_clickable(self.login_btn)).click()
        time.sleep(2)
        return self