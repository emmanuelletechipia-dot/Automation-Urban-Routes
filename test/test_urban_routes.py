import time
from data import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from pages.urban_routes_pages import UrbanRoutesPage
from utils.retrieve_code import retrieve_phone_code

class TestUrbanRoutes:

    driver = None

    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        self.driver = webdriver.Chrome(service=Service(), options=options)
        self.driver.get(data.urban_routes_url)
        self.routes_page =UrbanRoutesPage(self.driver)

    def test_1_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

    def test_2_select_comfort_tariff(self):

        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_button()
        assert self.routes_page.reader_comfort_icon_assert() == "Comfort"

    def test_3_select_phone_number(self):
        address_from = data.address_from
        address_to = data.address_to
        phone_number=data.phone_number
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_button()
        self.routes_page.click_phone_number_text()
        self.routes_page.fill_phone_number_popup(phone_number)
        assert self.routes_page.get_phone_number_assert() == "+11231231212"
        self.routes_page.click_next_phone_button()
        sms_code = retrieve_phone_code(self.driver)
        self.routes_page.fill_sms_code(sms_code)
        self.routes_page.click_confirm_code()
        assert phone_number in self.routes_page.get_linked_phone_number()



    def test_4_payment_method(self):
        address_from = data.address_from
        address_to = data.address_to
        card_number=data.card_number
        card_code=data.card_code
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_button()
        self.routes_page.click_payment_method()
        self.routes_page.click_add_card()
        self.routes_page.fill_card_number(card_number)
        self.routes_page.fill_card_code(card_code)
        self.routes_page.click_card_image()
        self.routes_page.click_card_submit()
        assert self.routes_page.is_card_checkbox_selected() is True
        self.routes_page.click_close_payment_modal()




    def test_5_message_for_driver(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_button()
        self.routes_page.set_message_for_driver(data.message_for_driver)
        assert self.routes_page.get_message_for_driver() == data.message_for_driver

    def test_6_order_blanket_and_tissues(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_button()
        self.routes_page.click_blanket_switch()



    def test_7_order_two_ice_creams(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_button()
        self.routes_page.add_ice_creams(2)
        assert self.routes_page.get_ice_cream_count() == "2"

    def test_8_car_search_modal_appears(self):
        address_from = data.address_from
        address_to = data.address_to
        phone_number = data.phone_number
        card_number = data.card_number
        card_code = data.card_code
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_button()
        self.routes_page.click_phone_number_text()
        self.routes_page.fill_phone_number_popup(phone_number)
        self.routes_page.click_next_phone_button()
        sms_code = retrieve_phone_code(self.driver)
        self.routes_page.fill_sms_code(sms_code)
        self.routes_page.click_confirm_code()
        self.routes_page.click_payment_method()
        self.routes_page.click_add_card()
        self.routes_page.fill_card_number(card_number)
        self.routes_page.fill_card_code(card_code)
        self.routes_page.click_card_image()
        self.routes_page.click_card_submit()
        self.routes_page.click_close_payment_modal()
        self.routes_page.set_message_for_driver(data.message_for_driver)
        self.routes_page.click_blanket_switch()
        self.routes_page.add_ice_creams(2)
        self.routes_page.click_smart_button()
        modal_title = self.routes_page.get_order_header_title()
        assert modal_title != ""

    def teardown_method(self):
        self.driver.quit()
