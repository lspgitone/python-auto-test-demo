from pages.login_page import LoginPage
from selenium import webdriver


def test_login():
    # 1. 先创建浏览器驱动（你之前漏掉了这个！）
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)

    # 2. 打开CSDN登录页
    driver.get("https://passport.csdn.net/login?comeFrom=fpw")

    # 3. 调用PO模式登录
    login = LoginPage(driver)
    login.click_password_login()  # 必须点密码登录
    login.input_username("18967194311")  # 账号
    login.input_password("yyy")  # 密码
    login.click_login_btn()  # 点击登录

    # 4. 关闭浏览器
    driver.quit()