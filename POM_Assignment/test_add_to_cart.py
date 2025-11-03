import time
from login_page import LoginPage
from home_pages import HomePage
from cart_pages import CartPage

def test_add_items_to_cart(setup):
    driver = setup
    login = LoginPage(driver)
    home = HomePage(driver)
    cart = CartPage(driver)

    #Login
    login.login("standard_user", "secret_sauce")

    #Add products
    home.add_product_to_cart("Sauce Labs Bolt T-Shirt")
    home.add_product_to_cart("Test.allTheThings() T-Shirt (Red)")

    #Verify cart badge
    assert home.get_cart_badge_count() == "2"

    #Go to cart and verify
    cart.open_cart()
    time.sleep(3) 
    #explicit wait
    assert cart.get_cart_items() == 2