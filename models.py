# ByteBites core data models
#
# Four classes:
#   Customer  - tracks a user's name and purchase history; verifies they are real
#   MenuItem  - a single food/drink item with name, price, category, and popularity_rating
#   Menu      - the full catalog of items; supports filtering by category and sorting
#   Order     - a single transaction grouping selected items and computing the total cost


class Customer:
    """A registered ByteBites user."""

    def __init__(self, name: str):
        self.name = name
        self.purchase_history: list = []  # list of Order objects added after checkout

    def is_valid_user(self) -> bool:
        """Return True if the customer has a non-empty name."""
        return bool(self.name and self.name.strip())

    def __repr__(self):
        return f"Customer(name={self.name!r}, orders={len(self.purchase_history)})"


class MenuItem:
    """A single food or drink item available in the app."""

    def __init__(self, name: str, price: float, category: str, popularity_rating: float):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating

    def __repr__(self):
        return (
            f"MenuItem(name={self.name!r}, price={self.price}, "
            f"category={self.category!r}, rating={self.popularity_rating})"
        )


class Menu:
    """The full catalog of MenuItems with filtering and sorting utilities."""

    def __init__(self):
        self.items: list[MenuItem] = []

    def add_item(self, item: MenuItem) -> None:
        """Add a MenuItem to the catalog."""
        self.items.append(item)

    def get_all_items(self) -> list[MenuItem]:
        """Return all items in the catalog."""
        return list(self.items)

    def filter_by_category(self, category: str) -> list[MenuItem]:
        """Return items whose category matches (case-insensitive)."""
        target = category.strip().lower()
        return [item for item in self.items if item.category.lower() == target]

    def sort_by_popularity(self) -> list[MenuItem]:
        """Return items sorted by popularity_rating descending (highest first)."""
        return sorted(self.items, key=lambda item: item.popularity_rating, reverse=True)

    def __repr__(self):
        return f"Menu(item_count={len(self.items)})"


class Order:
    """A single transaction for a customer."""

    def __init__(self, customer: Customer):
        self.customer = customer
        self.items: list[MenuItem] = []

    def add_item(self, item: MenuItem) -> None:
        """Add a MenuItem to this order."""
        self.items.append(item)

    def calculate_total(self) -> float:
        """Return the sum of prices for all items in the order."""
        return sum(item.price for item in self.items)

    def checkout(self) -> None:
        """Finalize the order and record it in the customer's history."""
        self.customer.purchase_history.append(self)

    def __repr__(self):
        return (
            f"Order(customer={self.customer.name!r}, "
            f"items={len(self.items)}, total={self.calculate_total():.2f})"
        )


# ---------------------------------------------------------------------------
# Quick manual check — run with: python models.py
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Build the menu catalog
    menu = Menu()
    menu.add_item(MenuItem("Spicy Burger", 9.99, "Burgers", 4.7))
    menu.add_item(MenuItem("Classic Burger", 8.49, "Burgers", 4.2))
    menu.add_item(MenuItem("Large Soda", 2.49, "Drinks", 4.5))
    menu.add_item(MenuItem("Iced Tea", 2.99, "Drinks", 4.0))
    menu.add_item(MenuItem("Chocolate Cake", 4.99, "Desserts", 4.8))
    menu.add_item(MenuItem("Miso Soup", 3.49, "Soups", 3.5))

    print("=== All items ===")
    for item in menu.get_all_items():
        print(" ", item)

    print("\n=== Drinks only ===")
    for item in menu.filter_by_category("Drinks"):
        print(" ", item)

    print("\n=== Sorted by popularity ===")
    for item in menu.sort_by_popularity():
        print(f"  [{item.popularity_rating}] {item.name}")

    # Customer and order
    customer = Customer("Alex")
    print(f"\n=== Customer valid? {customer.is_valid_user()} ===")

    order = Order(customer)
    order.add_item(menu.filter_by_category("Burgers")[0])  # Spicy Burger
    order.add_item(menu.filter_by_category("Drinks")[0])   # Large Soda

    print(f"\n=== Order total: ${order.calculate_total():.2f} ===")
    order.checkout()
    print(f"Purchase history length: {len(customer.purchase_history)}")
    print(order)
