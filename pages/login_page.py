"""Page Object страницы входа YouGile."""
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import settings


class LoginPage:
    """Страница входа в YouGile."""

    URL: str = f"{settings.UI_URL}/team/"
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    LOGIN_BUTTON = (
        By.XPATH,
        "//div[@role='button'][.//div[normalize-space()='Войти']]",
    )
    COMPANY_MENU = (By.CSS_SELECTOR, "[data-testid='my-company-item']")

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, 60)

    def open(self) -> None:
        """Открывает страницу входа (при сбое один раз перезагружает)."""
        self.driver.get(self.URL)
        try:
            WebDriverWait(self.driver, 20).until(
                EC.visibility_of_element_located(self.EMAIL_INPUT)
            )
        except TimeoutException:
            self.driver.save_screenshot("debug_login.png")
            self.driver.refresh()
            self.wait.until(
                EC.visibility_of_element_located(self.EMAIL_INPUT)
            )

    def login(self, email: str, password: str) -> None:
        """Вводит данные и нажимает «Войти»."""
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()

    def is_logged_in(self) -> bool:
        """Проверяет, что открыто рабочее пространство компании."""
        self.wait.until(EC.visibility_of_element_located(self.COMPANY_MENU))
        return True

    def is_login_form_visible(self) -> bool:
        """Проверяет, что показана форма входа."""
        self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        return True
