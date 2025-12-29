import pytest
import time
from pages.product_page import ProductPage


@pytest.mark.parametrize('link', [
    "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer0",
    "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer1",
    "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer2",
    "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer3",
    "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer4",
    "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer5",
    "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer6",
    pytest.param(
        "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer7",
        marks=pytest.mark.xfail(reason="Известный баг: сообщение об успешном добавлении не появляется")
    ),
    "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer8",
    "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer9"
])
def test_guest_can_add_product_to_basket_with_xfail(browser, link):
    """
    Тест с xfail для offer7 - баг с отсутствующим сообщением
    """
    page = ProductPage(browser, link)
    page.open()

    # Получаем данные товара
    product_name = page.get_product_name()
    product_price = page.get_product_price()

    print(f"\n🔍 Тестируем: {link}")
    print(f"   Товар: {product_name}")
    print(f"   Цена: {product_price}")

    # Добавляем товар в корзину
    page.add_to_basket()

    # Проверяем сообщение (здесь падает на offer7)
    page.should_be_success_message()

    # Проверяем корректность данных
    page.should_be_correct_product_name_in_message()
    page.should_be_correct_basket_total()

    print(f"   ✅ Тест пройден")