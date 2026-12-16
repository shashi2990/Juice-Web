import time
import pytest
from config.config import BASE_URL
from driver.driver_factory import DriverFactory
from pages.home_page import HomePage
from pages.register_page import RegisterPage


@pytest.fixture(scope="function")
def setup():
    driver = DriverFactory.get_driver()
    try:
        driver.get(BASE_URL)
        yield driver
    finally:
        driver.quit()


def test_register_new_user(setup):
    home_page = HomePage(setup)
    register_page = RegisterPage(setup)
    home_page.close_welcome_banner()
    time.sleep(5)
    home_page.dismiss_cookie_banner()
    setup.get(BASE_URL.rstrip('/') + '/#/register')
    register_page.fill_registration_form()
    register_page.submit_registration()
    register_page.wait.until(lambda driver: 'Registration successful' in driver.page_source,
                             message='Registration confirmation was not displayed')


@pytest.mark.skip(reason="Purchase flow incomplete; add cart and checkout assertions before enabling.")
def test_product_purchase(setup):
    HomePage(setup).scroll_and_paginate()
