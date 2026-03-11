import pytest
from models import Customer, MenuItem, Menu, Order


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def sample_menu():
    """A Menu pre-loaded with a mix of categories for use across tests."""
    menu = Menu()
    menu.add_item(MenuItem("Spicy Burger", 9.99, "Burgers", 4.7))
    menu.add_item(MenuItem("Classic Burger", 8.49, "Burgers", 4.2))
    menu.add_item(MenuItem("Large Soda", 2.49, "Drinks", 4.5))
    menu.add_item(MenuItem("Iced Tea", 2.99, "Drinks", 4.0))
    menu.add_item(MenuItem("Chocolate Cake", 4.99, "Desserts", 4.8))
    return menu


@pytest.fixture
def customer():
    return Customer("Alex")


@pytest.fixture
def empty_order(customer):
    return Order(customer)


# ---------------------------------------------------------------------------
# Customer tests
# ---------------------------------------------------------------------------

def test_customer_is_valid_with_name():
    """A customer with a non-empty name is a valid user."""
    c = Customer("Jordan")
    assert c.is_valid_user() is True


def test_customer_is_invalid_with_empty_name():
    """A customer with an empty or whitespace-only name is not valid."""
    assert Customer("").is_valid_user() is False
    assert Customer("   ").is_valid_user() is False


def test_customer_purchase_history_starts_empty():
    """A newly created customer has no purchase history."""
    c = Customer("Sam")
    assert c.purchase_history == []


# ---------------------------------------------------------------------------
# Order total tests
# ---------------------------------------------------------------------------

def test_order_total_is_zero_when_empty(empty_order):
    """An order with no items has a total of $0."""
    assert empty_order.calculate_total() == 0.0


def test_calculate_total_with_single_item(empty_order, sample_menu):
    """An order with one item totals to that item's price."""
    burger = sample_menu.filter_by_category("Burgers")[0]  # Spicy Burger $9.99
    empty_order.add_item(burger)
    assert empty_order.calculate_total() == pytest.approx(9.99)


def test_calculate_total_with_multiple_items(empty_order, sample_menu):
    """Adding a $9.99 burger and a $2.49 soda should total $12.48."""
    empty_order.add_item(MenuItem("Spicy Burger", 9.99, "Burgers", 4.7))
    empty_order.add_item(MenuItem("Large Soda", 2.49, "Drinks", 4.5))
    assert empty_order.calculate_total() == pytest.approx(12.48)


def test_checkout_records_order_in_customer_history(customer, empty_order, sample_menu):
    """After checkout, the order appears in the customer's purchase history."""
    empty_order.add_item(sample_menu.get_all_items()[0])
    empty_order.checkout()
    assert len(customer.purchase_history) == 1
    assert customer.purchase_history[0] is empty_order


# ---------------------------------------------------------------------------
# Menu filtering tests
# ---------------------------------------------------------------------------

def test_filter_by_category_returns_only_matching_items(sample_menu):
    """Filtering 'Drinks' returns only the two drink items."""
    drinks = sample_menu.filter_by_category("Drinks")
    assert len(drinks) == 2
    assert all(item.category == "Drinks" for item in drinks)


def test_filter_by_category_is_case_insensitive(sample_menu):
    """Category filtering works regardless of letter case."""
    assert len(sample_menu.filter_by_category("drinks")) == 2
    assert len(sample_menu.filter_by_category("DRINKS")) == 2


def test_filter_by_category_returns_empty_for_unknown_category(sample_menu):
    """Filtering by a category not in the menu returns an empty list."""
    result = sample_menu.filter_by_category("Sushi")
    assert result == []


# ---------------------------------------------------------------------------
# Menu sorting tests
# ---------------------------------------------------------------------------

def test_sort_by_popularity_returns_highest_first(sample_menu):
    """Items are returned sorted from highest to lowest popularity rating."""
    sorted_items = sample_menu.sort_by_popularity()
    ratings = [item.popularity_rating for item in sorted_items]
    assert ratings == sorted(ratings, reverse=True)


def test_sort_by_popularity_does_not_mutate_menu(sample_menu):
    """Sorting returns a new list without changing the internal catalog order."""
    original_order = [item.name for item in sample_menu.get_all_items()]
    sample_menu.sort_by_popularity()
    after_sort_order = [item.name for item in sample_menu.get_all_items()]
    assert original_order == after_sort_order


# ---------------------------------------------------------------------------
# Menu catalog tests
# ---------------------------------------------------------------------------

def test_add_item_increases_catalog_size():
    """Adding an item to an empty menu results in exactly one item."""
    menu = Menu()
    menu.add_item(MenuItem("Matcha Latte", 4.50, "Drinks", 4.6))
    assert len(menu.get_all_items()) == 1


def test_get_all_items_returns_copy_not_internal_list():
    """get_all_items() returns a new list so external mutations don't corrupt the menu."""
    menu = Menu()
    menu.add_item(MenuItem("Cookie", 1.99, "Desserts", 3.8))
    result = menu.get_all_items()
    result.clear()
    assert len(menu.get_all_items()) == 1
