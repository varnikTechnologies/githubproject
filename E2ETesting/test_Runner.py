from playwright.async_api import Page
from random_Data import RandomData

def test_runner(page: Page):
    page.goto("https://www.saucedemo.com/")
    random_data = RandomData()
    fname = random_data.get_first_name()
    page.get_by_placeholder("Username").fill(fname)
    page.wait_for_timeout(4000)
