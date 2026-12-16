import data
import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    comfort_tariff = (By.XPATH, "//div[text()='Comfort']")

    phone_button = (By.XPATH, "//div[text()='Número de teléfono']")

    phone_input = (By.ID, "phone")

    next_button = (By.XPATH, "//button[text()='Siguiente']")

    confirm_button = (By.XPATH, "//button[text()='Confirmar']")

    phone_code_input = (By.ID, "code")

    close_phone_modal = (By.CLASS_NAME, "section-close")

    payment_method_button = (By.CSS_SELECTOR, ".pp-button.filled")

    add_card_option = (By.XPATH, "//div[text()='Agregar tarjeta']")

    card_number_input = (By.ID, "number")

    card_code_input = (By.CSS_SELECTOR, "input#code.card-input")

    add_card_button = (By.XPATH, "//button[text()='Agregar']")

    close_payment_modal = (By.CSS_SELECTOR, ".section.active .section-close")

    comment_input = (By.ID, "comment")

    blanket_switch = (By.CSS_SELECTOR, ".r-sw")

    ice_cream_plus = (By.CSS_SELECTOR, ".counter-plus")

    ice_cream_counter = (By.XPATH, "(//div[@class='counter-value'])[1]")

    order_taxi_button = (By.CSS_SELECTOR, ".smart-button")

    search_car_modal = (By.XPATH, "//div[text()='Buscar automóvil']")

    driver_modal = (By.XPATH, "//div[contains(text(),'El conductor llegará')]")

    request_taxi_button = (By.XPATH, "//button[text()='Pedir un taxi']")

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        WebDriverWait(self.driver, 30).until(
            expected_conditions.visibility_of_element_located(
                self.from_field
            )
        )

        self.driver.find_element(
            *self.from_field
        ).send_keys(from_address)

    def set_to(self, to_address):
        WebDriverWait(self.driver, 30).until(
            expected_conditions.visibility_of_element_located(
                self.to_field
            )
        )

        self.driver.find_element(
            *self.to_field
        ).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def get_comment(self):
        return self.driver.find_element(*self.comment_input).get_property("value")

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def click_request_taxi(self):
        WebDriverWait(self.driver, 30).until(
            expected_conditions.element_to_be_clickable(
                self.request_taxi_button
            )
        ).click()

    def select_comfort(self):
        WebDriverWait(self.driver, 30).until(
            expected_conditions.element_to_be_clickable(
                self.comfort_tariff
            )
        ).click()

    def click_phone_button(self):
        WebDriverWait(self.driver, 30).until(
            expected_conditions.element_to_be_clickable(
                self.phone_button
            )
        ).click()

    def enter_phone(self, phone):
        self.driver.find_element(*self.phone_input).send_keys(phone)

    def click_next(self):
        self.driver.find_element(*self.next_button).click()

    def enter_phone_code(self, code):
        WebDriverWait(self.driver, 30).until(
            expected_conditions.visibility_of_element_located(
                self.phone_code_input
            )
        )

        self.driver.find_element(
            *self.phone_code_input
        ).send_keys(code)

    def click_confirm(self):
        WebDriverWait(self.driver, 30).until(
            expected_conditions.element_to_be_clickable(
                self.confirm_button
            )
        ).click()

    def close_phone_window(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.close_phone_modal
            )
        ).click()

    def click_payment_method(self):
        element = WebDriverWait(
            self.driver, 20
        ).until(
            expected_conditions.element_to_be_clickable(
                self.payment_method_button
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

        element.click()

    def click_add_card_option(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.add_card_option
            )
        ).click()

    def enter_card(self, number, code):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.card_number_input
            )
        ).send_keys(number)

        cvv = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.card_code_input
            )
        )

        cvv.send_keys(code)
        cvv.send_keys(Keys.TAB)

    def click_add_card(self):
        WebDriverWait(self.driver, 20).until(
            expected_conditions.element_to_be_clickable(
                self.add_card_button
            )
        ).click()

    def enter_comment(self, text):
        comment = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.comment_input
            )
        )

        comment.send_keys(text)

    def select_blanket(self):
        blanket = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.blanket_switch
            )
        )
        self.driver.execute_script(
            "arguments[0].click();",
            blanket
        )

    def get_ice_cream_count(self):
        return self.driver.find_element(
            *self.ice_cream_counter
        ).text

    def add_ice_cream(self):
        plus = WebDriverWait(self.driver, 20).until(
            expected_conditions.presence_of_element_located(
                self.ice_cream_plus
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            plus
        )

        self.driver.execute_script(
            "arguments[0].click();",
            plus
        )

        self.driver.execute_script(
            "arguments[0].click();",
            plus
        )

    def order_taxi(self):
        button = WebDriverWait(self.driver, 30).until(
            expected_conditions.presence_of_element_located(
                self.order_taxi_button
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            button
        )

        self.driver.execute_script(
            "arguments[0].click();",
            button
        )

    def wait_search_car_modal(self):
        return WebDriverWait(self.driver, 30).until(
            expected_conditions.visibility_of_element_located(
                self.search_car_modal
            )
        )


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        from selenium.webdriver.chrome.options import Options

        options = Options()
        options.set_capability("goog:loggingPrefs",{"performance": "ALL"})

        cls.driver = webdriver.Chrome(options=options)

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_select_comfort(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)
        page.set_route(data.address_from, data.address_to)

        page.click_request_taxi()

        page.select_comfort()

    def test_add_phone(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)
        page.set_route(data.address_from, data.address_to)

        page.click_request_taxi()

        page.select_comfort()

        page.click_phone_button()

    def test_phone_verification(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)
        page.set_route(data.address_from, data.address_to)

        page.click_request_taxi()

        page.select_comfort()

        page.click_phone_button()

        page.enter_phone(data.phone_number)

        page.click_next()

        code = retrieve_phone_code(self.driver)

        page.enter_phone_code(code)

        page.click_confirm()

    def test_add_card(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_request_taxi()
        page.select_comfort()

        page.click_phone_button()
        page.enter_phone(data.phone_number)
        page.click_next()

        code = retrieve_phone_code(self.driver)

        page.enter_phone_code(code)
        page.click_confirm()

        page.click_payment_method()
        page.click_add_card_option()

        page.enter_card(
            data.card_number,
            data.card_code
        )

        page.click_add_card()

    def test_add_comment(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_request_taxi()
        page.select_comfort()

        page.click_phone_button()
        page.enter_phone(data.phone_number)
        page.click_next()

        code = retrieve_phone_code(self.driver)

        page.enter_phone_code(code)
        page.click_confirm()

        page.click_payment_method()
        page.click_add_card_option()

        page.enter_card(
            data.card_number,
            data.card_code
        )

        page.click_add_card()

        page.enter_comment(
            data.message_for_driver
        )

        assert page.get_comment() == data.message_for_driver

    def test_add_blanket_and_tissues(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_request_taxi()
        page.select_comfort()

        page.click_phone_button()
        page.enter_phone(data.phone_number)
        page.click_next()

        code = retrieve_phone_code(self.driver)

        page.enter_phone_code(code)
        page.click_confirm()

        page.click_payment_method()
        page.click_add_card_option()

        page.enter_card(
            data.card_number,
            data.card_code
        )

        page.click_add_card()

        page.select_blanket()

    def test_add_ice_cream(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_request_taxi()
        page.select_comfort()

        page.click_phone_button()
        page.enter_phone(data.phone_number)
        page.click_next()

        code = retrieve_phone_code(self.driver)

        page.enter_phone_code(code)
        page.click_confirm()

        page.click_payment_method()
        page.click_add_card_option()

        page.enter_card(
            data.card_number,
            data.card_code
        )

        page.click_add_card()

        page.add_ice_cream()

        assert page.get_ice_cream_count() == "2"

    def test_order_taxi(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_request_taxi()
        page.select_comfort()

        page.click_phone_button()
        page.enter_phone(data.phone_number)
        page.click_next()

        code = retrieve_phone_code(self.driver)

        page.enter_phone_code(code)
        page.click_confirm()

        page.click_payment_method()
        page.click_add_card_option()

        page.enter_card(
            data.card_number,
            data.card_code
        )

        page.click_add_card()

        page.add_ice_cream()

        assert page.get_ice_cream_count() == "2"

        page.order_taxi()

        assert page.wait_search_car_modal()



    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
