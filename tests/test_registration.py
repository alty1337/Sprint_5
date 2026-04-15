from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import random

from locators import (
    EMAIL_INPUT,
    ERROR_FIELDS,
    ERROR_MESSAGE_TEXT,
    LOGOUT_BUTTON,
    PASSWORD_INPUT,
    REGISTRATION_TITLE,
    REPEAT_PASSWORD_INPUT,
    USER_NAME_TEXT,
)


class TestRegistration:
    def test_user_registration(self, driver):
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

        actual_user_name = wait.until(expected_conditions.visibility_of_element_located(USER_NAME_TEXT)).text
        expected_user_name = "User."

        assert actual_user_name == expected_user_name

    def test_registration_with_invalid_email(self, driver):
        wait = WebDriverWait(driver, 20)

        driver.get("https://qa-desk.stand.praktikum-services.ru/registration")
        wait.until(expected_conditions.visibility_of_element_located(REGISTRATION_TITLE))

        driver.find_element(*EMAIL_INPUT).send_keys("wrong_email")
        driver.find_element(*PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys("Password123" + Keys.ENTER)

        wait.until(expected_conditions.visibility_of_element_located(ERROR_MESSAGE_TEXT))

        actual_result = (driver.find_element(*ERROR_MESSAGE_TEXT).text == "Ошибка" and len(driver.find_elements(*ERROR_FIELDS)) == 3)
        expected_result = True

        assert actual_result == expected_result

    def test_registration_existing_user(self, driver):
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

        driver.get("https://qa-desk.stand.praktikum-services.ru/registration")
        wait.until(expected_conditions.visibility_of_element_located(REGISTRATION_TITLE))

        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys("Password123" + Keys.ENTER)

        wait.until(expected_conditions.visibility_of_element_located(ERROR_MESSAGE_TEXT))

        actual_result = (driver.find_element(*ERROR_MESSAGE_TEXT).text == "Ошибка" and len(driver.find_elements(*ERROR_FIELDS)) == 3)
        expected_result = True

        assert actual_result == expected_result
