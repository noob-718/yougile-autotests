"""Page Object главной страницы рабочего пространства."""
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class MainPage:
    """Рабочее пространство компании после входа."""

    PROFILE_MENU = (By.CSS_SELECTOR, "[data-testid='profile-menu-item']")
    LOGOUT_LINK = (By.CSS_SELECTOR, "[data-testid='logout-link']")

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, 20)

    def logout(self) -> None:
        """Открывает профиль и нажимает «Выход из аккаунта»."""
        self.wait.until(EC.element_to_be_clickable(self.PROFILE_MENU)).click()
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_LINK)).click()
