from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def add_to_basket(self):
        """Добавляет товар в корзину и решает задачу"""
        add_button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        add_button.click()
        return self.solve_quiz_and_get_code()

    def get_product_name(self):
        """Возвращает название товара"""
        return self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text

    def get_product_price(self):
        """Возвращает цену товара"""
        return self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text

    def should_be_correct_product_name_in_message(self):
        """Проверяет название товара в сообщении"""
        expected_name = self.get_product_name()
        actual_name = self.browser.find_element(*ProductPageLocators.ALERT_PRODUCT_NAME).text
        assert expected_name == actual_name, \
            f"Название товара не совпадает. Ожидалось: '{expected_name}', получено: '{actual_name}'"

    def should_be_correct_basket_total(self):
        """Проверяет стоимость корзины"""
        expected_price = self.get_product_price()
        actual_price = self.browser.find_element(*ProductPageLocators.ALERT_BASKET_TOTAL).text
        assert expected_price == actual_price, \
            f"Стоимость корзины не совпадает. Ожидалось: '{expected_price}', получено: '{actual_price}'"

    def test_product_added_to_basket(self):
        """
        Полный тест: добавляет товар и проверяет корректность
        Возвращает проверочный код для Stepik
        """
        # Получаем данные товара ДО добавления
        product_name = self.get_product_name()
        product_price = self.get_product_price()

        print(f"\nТестируем товар: {product_name}")
        print(f"Цена товара: {product_price}")

        # Добавляем в корзину и получаем код
        code = self.add_to_basket()

        # Проверяем сообщения
        self.should_be_correct_product_name_in_message()
        self.should_be_correct_basket_total()

        return code