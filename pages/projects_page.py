"""Page Object работы с проектами и задачами."""
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys


class ProjectsPage:
    """Создание и переименование проектов, создание задач."""

    ADD_PROJECT_BUTTON = (
        By.CSS_SELECTOR,
        "[data-testid='add-project-button']",
    )
    ADD_DEFAULT_PROJECT = (
        By.CSS_SELECTOR,
        "[data-testid='menu-item-add-default-project']",
    )
    PROJECT_NAME_INPUT = (
        By.XPATH,
        "(//div[contains(@class,'project-participants__popup')]"
        "//input[@type='text'])[1]",
    )
    SUBMIT_PROJECT_BUTTON = (
        By.XPATH,
        "(//div[@role='button'])[last()]",
    )
    RENAME_ITEM = (By.CSS_SELECTOR, "[data-testid='menu-item-edit']")
    RENAME_INPUT = (
        By.CSS_SELECTOR,
        "[data-testid='edit-title-project-popup'] input",
    )
    RENAME_SAVE_BUTTON = (
        By.XPATH,
        "//*[@data-testid='edit-title-project-popup']"
        "//*[normalize-space()='Сохранить']",
    )
    ADD_TASK_LINK = (
        By.XPATH,
        "//span[normalize-space()='Добавить задачу' "
        "or normalize-space()='Add task']",
    )
    TASK_NAME_INPUT = (
        By.CSS_SELECTOR,
        "[data-testid='board-task-input-name']",
    )
    TASK_CARD = (By.CSS_SELECTOR, "[data-testid='board-task-card']")

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, 60)

    @staticmethod
    def project_item(title: str) -> tuple:
        """Локатор строки проекта в левом меню по названию."""
        return (
            By.XPATH,
            "//*[@data-testid='project-item']"
            f"[.//div[normalize-space()='{title}']]",
        )

    def create_project(self, title: str) -> None:
        """Создаёт проект через меню «+» рядом с «Моя компания»."""
        add_button = self.wait.until(
            EC.presence_of_element_located(self.ADD_PROJECT_BUTTON)
        )
        self.driver.execute_script("arguments[0].click();", add_button)
        menu_item = self.wait.until(
            EC.presence_of_element_located(self.ADD_DEFAULT_PROJECT)
        )
        self.driver.execute_script("arguments[0].click();", menu_item)
        try:
            field = self.wait.until(
                EC.visibility_of_element_located(self.PROJECT_NAME_INPUT)
            )
        except Exception:
            self.driver.save_screenshot("debug.png")
            raise
        field.send_keys(title)
        submit = self.wait.until(
            EC.element_to_be_clickable(self.SUBMIT_PROJECT_BUTTON)
        )
        submit.click()

    def is_project_in_menu(self, title: str) -> bool:
        """Проверяет, что проект появился в левом меню."""
        self.wait.until(
            EC.visibility_of_element_located(self.project_item(title))
        )
        return True

    def rename_project(self, old_title: str, new_title: str) -> None:
        """Переименовывает проект через меню «⋮»."""
        row = self.wait.until(
            EC.visibility_of_element_located(self.project_item(old_title))
        )
        ActionChains(self.driver).move_to_element(row).perform()
        row.find_element(By.XPATH, ".//div[contains(@class,'grid')]").click()
        self.wait.until(EC.element_to_be_clickable(self.RENAME_ITEM)).click()
        field = self.wait.until(
            EC.visibility_of_element_located(self.RENAME_INPUT)
        )
        field.clear()
        field.send_keys(new_title)
        self.wait.until(
            EC.element_to_be_clickable(self.RENAME_SAVE_BUTTON)
        ).click()

    def create_task(self, title: str) -> None:
        """Создаёт задачу в первой колонке доски."""
        link = self.wait.until(
            EC.presence_of_element_located(self.ADD_TASK_LINK)
        )
        self.wait.until(EC.visibility_of(link))
        self.driver.execute_script("arguments[0].click();", link)
        try:
            field = self.wait.until(
                EC.presence_of_element_located(self.TASK_NAME_INPUT)
            )
        except Exception:
            self.driver.save_screenshot("debug.png")
            raise
        field.send_keys(title, Keys.ENTER)

    def is_task_on_board(self, title: str) -> bool:
        """Проверяет, что карточка задачи отображается на доске."""
        locator = (
            By.XPATH,
            f"//*[@data-testid='board-task-card'][contains(., '{title}')]",
        )
        self.wait.until(EC.visibility_of_element_located(locator))
        return True
