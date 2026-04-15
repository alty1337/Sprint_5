from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import random

from locators import (
    DROP_DOWN_OPTION_BUTTONS,
    DROPDOWN_ARROW_BUTTONS,
    EMAIL_INPUT,
    LISTING_DESCRIPTION_INPUT,
    LISTING_NAME_INPUT,
    LISTING_PRICE_INPUT,
    NEW_CONDITION_LABEL,
    NEW_LISTING_TITLE,
    MY_LISTINGS_BLOCK,
    PASSWORD_INPUT,
    PLACE_AD_BUTTON,
    PUBLISH_BUTTON,
    REGISTRATION_TITLE,
    REPEAT_PASSWORD_INPUT,
    SUGGESTED_LOGIN_TITLE,
    USER_NAME_TEXT,
)


class TestCreateListing:
    def test_guest_cannot_create_listing(self, driver):
        wait = WebDriverWait(driver, 20)

        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        wait.until(expected_conditions.visibility_of_element_located(PLACE_AD_BUTTON))

        driver.find_element(*PLACE_AD_BUTTON).click()

        actual_title = wait.until(expected_conditions.visibility_of_element_located(SUGGESTED_LOGIN_TITLE)).text
        expected_title = "Чтобы разместить объявление, авторизуйтесь"

        assert actual_title == expected_title

    def test_authorized_user_can_create_listing(self, driver):
        wait = WebDriverWait(driver, 20)
        random_email = random.randint(100000, 999999)
        email = f"autotest_{random_email}@mail.ru"
        random_title = random.randint(1000, 9999)
        listing_title = f"TestProduct_{random_title}"

        driver.get("https://qa-desk.stand.praktikum-services.ru/registration")
        wait.until(expected_conditions.visibility_of_element_located(REGISTRATION_TITLE))

        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys("Password123" + Keys.ENTER)

        wait.until(expected_conditions.visibility_of_element_located(USER_NAME_TEXT))
        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        wait.until(expected_conditions.visibility_of_element_located(PLACE_AD_BUTTON))
        driver.find_element(*PLACE_AD_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(NEW_LISTING_TITLE))

        driver.find_element(*LISTING_NAME_INPUT).send_keys(listing_title)
        driver.find_element(*LISTING_DESCRIPTION_INPUT).send_keys("Test description")
        driver.find_element(*LISTING_PRICE_INPUT).send_keys("1500")

        driver.find_elements(*DROPDOWN_ARROW_BUTTONS)[0].click()
        for button in driver.find_elements(*DROP_DOWN_OPTION_BUTTONS):
            if button.is_displayed() and button.text == "Книги":
                button.click()
                break

        driver.find_elements(*DROPDOWN_ARROW_BUTTONS)[1].click()
        for button in driver.find_elements(*DROP_DOWN_OPTION_BUTTONS):
            if button.is_displayed() and button.text == "Казань":
                button.click()
                break

        driver.find_element(*NEW_CONDITION_LABEL).click()
        driver.find_element(*PUBLISH_BUTTON).click()

        wait.until(expected_conditions.visibility_of_element_located(PLACE_AD_BUTTON))
        driver.get("https://qa-desk.stand.praktikum-services.ru/profile")

        actual_result = wait.until(expected_conditions.text_to_be_present_in_element(MY_LISTINGS_BLOCK, listing_title))
        expected_result = True

        assert actual_result == expected_result
