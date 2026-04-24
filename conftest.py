# 导入操作系统相关功能库，主要用于读取环境变量
import os

# 导入 pytest 测试框架
import pytest

# 导入 selenium 浏览器驱动核心类
from selenium import webdriver

# 导入 Chrome 驱动服务类（用于配置驱动路径）
from selenium.webdriver.chrome.service import Service

# 自动下载/管理 Chrome 驱动，无需手动下载 chromedriver，解决驱动版本不匹配问题
from webdriver_manager.chrome import ChromeDriverManager

# 导入 Chrome 浏览器配置类，用于设置窗口、无界面、代理等
from selenium.webdriver.chrome.options import Options


# 定义 pytest 夹具（Fixture）
# 作用：给所有测试用例**自动提供浏览器驱动 driver**，自动打开/关闭浏览器
@pytest.fixture
def driver():
    # ====================== 【1】创建 Chrome 配置对象 ======================
    options = Options()

    # ====================== 【2】根据环境动态配置浏览器 ======================
    # 判断是否为【服务器/自动化流水线】环境（CI = Continuous Integration）
    if os.getenv("CI"):
        # 无界面模式（服务器没有显示器，必须加）
        options.add_argument("--headless")
        # 解决 Linux 服务器权限问题
        options.add_argument("--no-sandbox")
        # 解决资源不足导致的浏览器崩溃问题
        options.add_argument("--disable-dev-shm-usage")
    else:
        # 本地开发环境：启动时自动窗口最大化
        options.add_argument("--start-maximized")

    # ====================== 【3】自动下载/匹配 Chrome 驱动 ======================
    # Service = 驱动服务，用于管理驱动进程
    # ChromeDriverManager().install() = 自动找对应版本驱动并安装
    service = Service(ChromeDriverManager().install())

    # ====================== 【4】创建浏览器驱动对象 ======================
    driver = webdriver.Chrome(service=service, options=options)

    # ====================== 【5】关闭隐式等待，只使用显式等待 ======================
    # 企业级最佳实践：隐式等待 + 显式等待混用会导致不稳定
    driver.implicitly_wait(0)

    # ====================== 【6】提供 driver 给测试用例使用 ======================
    yield driver

    # ====================== 【7】测试用例执行完，自动关闭浏览器 ======================
    driver.quit()