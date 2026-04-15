from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import random

from locators import (
    EMAIL_INPUT,
    LOGIN_TITLE,
    LOGOUT_BUTTON,
    PASSWORD_INPUT,
    REGISTRATION_TITLE,
    REPEAT_PASSWORD_INPUT,
    USER_NAME_TEXT,
)


class TestLogin:
    def test_user_login(self, driver):
        wait = WebDriverWait(driver, 20)
        random_number = random.randint(100000, 999999)
        email = f"autotest_{random_number}@mail.ru"

        driver.get("https://qa-desk.stand.praktikum-services.ru/registration")
        wait.until(expected_conditions.visibility_of_element_located(REGISTRATION_TITLE))

        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys("Password123" + Keys.ENTER)

        wait.until(expected_conditions.visibility_of_element_located(USER_NAME_TEXT))
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        driver.find_element(*LOGOUT_BUTTON).click()
        wait.until(expected_conditions.invisibility_of_element_located(USER_NAME_TEXT))

        driver.get("https://qa-desk.stand.praktikum-services.ru/login")
        wait.until(expected_conditions.visibility_of_element_located(LOGIN_TITLE))

        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys("Password123" + Keys.ENTER)

        wait.until(expected_conditions.visibility_of_element_located(USER_NAME_TEXT))
        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        actual_user_name = wait.until(expected_conditions.visibility_of_element_located(USER_NAME_TEXT)).text
        expected_user_name = "User."

        assert actual_user_name == expected_user_name
