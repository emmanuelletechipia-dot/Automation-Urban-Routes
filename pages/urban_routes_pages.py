
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC #EC para abreviar Expected conditions
from selenium.webdriver.support.wait import WebDriverWait


class UrbanRoutesPage:
        #test1 SET ROUTE
        from_field = (By.ID, 'from')
        to_field = (By.ID, 'to')
        #test2 SELECT COMFORT TARIF
        request_taxi_button =(By.CSS_SELECTOR, '.button.round')
        comfort_icon =(By.XPATH, '//div[@class="tcard-title" and text()="Comfort"]')
        comfort_icon_assert =(By.CSS_SELECTOR, '.tcard.active .tcard-title')
        #test 3 PHONE NUMBER
        phone_number_text = (By.CLASS_NAME, 'np-button')
        phone_number_popup = (By.ID, "phone")
        phone_number_next = next_phone_button = (By.CSS_SELECTOR, '.section.active .button.full')
        payment_method_button =(By.CLASS_NAME, 'pp-text')
        sms_code_field = (By.ID, 'code')
        confirm_code_button = (By.XPATH, '//button[text()="Confirmar"]')
        phone_number_value_assert = (By.CLASS_NAME,'np-button')
        #test 4 ADD CARD
        add_card = (By.CLASS_NAME, 'pp-plus')
        card_number_field = (By.ID, 'number')
        card_code_field = (By.CSS_SELECTOR, '.card-input#code')
        card_code_image =(By.CLASS_NAME, 'plc')
        card_submit_button = (By.XPATH, '//button[text()="Agregar"]')
        card_close_button = (By.CSS_SELECTOR,'.payment-modal .close-button')
        card_selected_assert = (By.CSS_SELECTOR, '.pp-value-text')
        card_added_assert = (By.ID, 'card-1')
        payment_close_button = (By.CSS_SELECTOR, '.payment-picker.open .section.active .close-button.section-close')
        #test 5 COMMENT TO DRIVER
        comment_field = (By.ID, 'comment')
        #test 6 BLANKET
        blanket_switch = (By.CLASS_NAME, 'r-sw')
        #test 7 ICE CREAM ADDED
        ice_cream_plus = (By.CSS_SELECTOR, '.counter-plus')
        ice_cream_counter = (By.CSS_SELECTOR, '.counter-value')
        #test 8 SET TRAVEL
        smart_button = (By.CSS_SELECTOR, '.smart-button-main')
        #test 9 SKIPPING TIME TRAVEL
        order_header_title = (By.CSS_SELECTOR, '.order-header-title')


        def __init__(self, driver):
            self.driver = driver
            self.wait = WebDriverWait(driver, 6)

        #Test 1 methods
        def set_from(self, from_address):
            # Espera hasta 10 segundos a que el campo sea visible antes de escribir
            field = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.from_field)
            )
            field.clear()
            field.send_keys(from_address)

        def set_to(self, to_address):
            # Espera específicamente al campo 'to_field'
            field = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.to_field)
            )
            field.clear()
            field.send_keys(to_address)

        def get_from(self):
            return WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.from_field)
            ).get_attribute('value')

        def get_to(self):
            return WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.to_field)
            ).get_attribute('value')

        def set_route(self, address_from, address_to):
            self.set_from(address_from)
            self.set_to(address_to)
        #Test 2 methods


        def get_request_taxi_button(self):    #Obtener boton taxi
            return self.wait.until(EC.element_to_be_clickable(self.request_taxi_button))

        def click_request_taxi_button(self):
            self.get_request_taxi_button().click()

        def get_comfort_icon(self):           #Obtener icono comfort
            return self.wait.until(EC.element_to_be_clickable(self.comfort_icon))

        def click_comfort_button(self):
            self.get_comfort_icon().click()

        def get_comfort_icon_assert(self):
            return self.wait.until(EC.presence_of_element_located(self.comfort_icon_assert))

        def reader_comfort_icon_assert(self):
            return self.get_comfort_icon_assert().text

    #Test 3 methods
        def get_phone_number_text(self):
            return self.wait.until(EC.element_to_be_clickable(self.phone_number_text))

        def click_phone_number_text(self):
            self.get_phone_number_text().click()

        def get_phone_number_popup(self):
            return self.wait.until(EC.element_to_be_clickable(self.phone_number_popup))


        def fill_phone_number_popup(self, phone_number_popup):
            phone_number_field = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.ID, "phone"))
            )

            phone_number_field.clear()

            phone_number_field.send_keys(phone_number_popup)

        def get_phone_number_assert(self):
            return WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.phone_number_popup)
            ).get_attribute('value')

        def get_request_next_phone_button(self): #obtener boton next
            return self.wait.until(EC.element_to_be_clickable(self.phone_number_next))

        def click_next_phone_button(self):
            self.get_request_next_phone_button().click()

        def fill_sms_code(self, sms_code):
            self.wait.until(EC.visibility_of_element_located(self.sms_code_field)).send_keys(sms_code)

        def click_confirm_code(self):
            self.wait.until(EC.element_to_be_clickable(self.confirm_code_button)).click()

        def get_linked_phone_number(self):
            return self.wait.until(EC.visibility_of_element_located(self.phone_number_value_assert)).text
    # Test 4 methods

        def get_payment_method(self):  # Obtener boton metodo de pago
            return self.wait.until(EC.element_to_be_clickable(self.payment_method_button))

        def click_payment_method(self):
            self.get_payment_method().click()

        def get_add_card(self):  # Obtener boton metodo de pago
            return self.wait.until(EC.element_to_be_clickable(self.add_card))

        def click_add_card(self):
            self.get_add_card().click()

        def fill_card_number(self, card_number):
            card_number_field = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located((By.ID, 'number'))
            )

            card_number_field.clear()

            card_number_field.send_keys(card_number)

        def fill_card_code(self, card_code):
            self.wait.until(EC.visibility_of_element_located(self.card_code_field)).send_keys(card_code)

        def get_card_image(self):
            return self.wait.until(EC.presence_of_element_located(self.card_code_image))

        def click_card_image(self):
            self.get_card_image().click()


        def click_card_submit(self):
            self.wait.until(EC.element_to_be_clickable(self.card_submit_button)).click()

        def is_card_checkbox_selected(self):
            return self.wait.until(EC.presence_of_element_located(self.card_added_assert)).is_selected()

        def get_close_payment_modal(self):
            return self.wait.until(EC.element_to_be_clickable(self.payment_close_button))

        def click_close_payment_modal(self):
            self.get_close_payment_modal().click()

        def get_card_selected_assert(self):
            return self.wait.until(EC.visibility_of_element_located(self.card_selected_assert)).text
        #test 5 methods

        def set_message_for_driver(self, message):
                self.wait.until(EC.visibility_of_element_located(self.comment_field)).send_keys(message)

        def get_message_for_driver(self):
                return self.wait.until(EC.visibility_of_element_located(self.comment_field)).get_attribute('value')
        #test 6 methods

        def get_blanket_switch(self):
            return self.wait.until(EC.element_to_be_clickable(self.blanket_switch))

        def click_blanket_switch(self):
                self.wait.until(EC.element_to_be_clickable(self.blanket_switch)).click()
        #test 7 methods

        def add_ice_creams(self, count=2):
                plus_btn = self.wait.until(EC.element_to_be_clickable(self.ice_cream_plus))
                for _ in range(count):
                    plus_btn.click()

        def get_ice_cream_count(self):
                return self.wait.until(EC.visibility_of_element_located(self.counter_value)).text if hasattr(self,
                                                                                                             'counter_value') else \
                    self.wait.until(EC.visibility_of_element_located(self.ice_cream_counter)).text
       #test 8 methods
        def click_smart_button(self):
                self.wait.until(EC.element_to_be_clickable(self.smart_button)).click()

        def get_order_header_title(self):
                return self.wait.until(EC.visibility_of_element_located(self.order_header_title)).text



